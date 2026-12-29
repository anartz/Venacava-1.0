# wintest.py PORT EXE...: tries the server out as people and programs do. Runs on Windows, and on Linux with Wine.
import atexit,base64,http.client,json,os,re,shutil,socket,ssl,subprocess,sys,tempfile,threading,time,hashlib,struct,zlib
import http.cookiejar,urllib.request,urllib.parse,urllib.error
sys.stdout.reconfigure(encoding='utf8',errors='replace'); port=int(sys.argv[1]); exe=sys.argv[2:]; real=os.name=="nt"
top=os.path.abspath("try"); shutil.rmtree(top,ignore_errors=True); os.makedirs(top)
bad=[]; done=0
def ok(what,yes,more=""):
    global done; done+=1
    if not yes: bad.append(what); print("WRONG:",what,str(more)[:300],flush=True)
class Server:
    def __init__(s,*more,data="data",wait=True,p=port,tls=False):
        s.out=[]; s.p=subprocess.Popen([*exe,"--data",data,"--port",str(p),*more],cwd=top,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
        atexit.register(lambda: s.p.poll() is None and s.p.kill())
        threading.Thread(target=lambda:[s.out.append(l.decode("utf8","replace")) for l in s.p.stdout],daemon=True).start()
        if wait:
            for _ in range(150):
                try: socket.create_connection(("127.0.0.1",p),1).close(); break
                except OSError: time.sleep(.1)
                if s.p.poll() is not None: break
            time.sleep(.5)
    def text(s): return "".join(s.out)
    def end(s): s.p.kill(); s.p.wait(20); time.sleep(.3)
u=v=f"http://127.0.0.1:{port}"
def client():
    o=urllib.request.build_opener(urllib.request.ProxyHandler({}),urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); o.addheaders=[("Origin",u)]; return o
def ask(method,path,body=None,**h):
    c=http.client.HTTPConnection("127.0.0.1",port,timeout=60); head={"Authorization":"Basic "+base64.b64encode(b"emma:long enough 1").decode()}
    for k,v in h.items(): head[k.replace("_","-")]=v
    c.request(method,path,body,head); r=c.getresponse(); d=r.read(); c.close(); r.data=d; return r
q=urllib.parse.quote
if real: subprocess.run(["tzutil","/s","Romance Standard Time"],check=True)
else: os.environ["TZ"]="Europe/Madrid"
srv=Server(); ok("starts",srv.p.poll() is None,srv.text()); print(srv.text())
code=re.search(r"code=([\w-]+)",srv.text()).group(1)
o=client(); r=o.open(u+"/setup",urllib.parse.urlencode({"code":code,"name":"emma","password":"long enough 1"}).encode(),timeout=60); page=r.read().decode()
ok("first account","/files/" in r.url,r.url); seal=re.search(r"name='seal' value='([^']+)'",page).group(1)
F=os.path.join(top,"data","users","emma","files")
def upload(name,data,where=""):
    b="xxBOUNDxx"; body=f'--{b}\r\nContent-Disposition: form-data; name="seal"\r\n\r\n{seal}\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="'.encode()+name.encode()+b'"\r\nContent-Type: application/octet-stream\r\n\r\n'+data+f"\r\n--{b}--\r\n".encode()
    return o.open(urllib.request.Request(u+"/upload/"+where,body,{"Content-Type":f"multipart/form-data; boundary={b}"}),timeout=100)
def do(act,**f): 
    f["seal"]=seal
    try: r=o.open(u+"/do/"+act,urllib.parse.urlencode(f,doseq=True).encode(),timeout=60); return r.status,r.read().decode("utf8","replace")
    except urllib.error.HTTPError as e: return e.code,e.read().decode("utf8","replace")
def read(p): 
    with open(p,"rb") as f: return f.read()
there=lambda: sorted(os.listdir(F))
# files
big=os.urandom(12_000_000); upload("Big one.bin",big); ok("upload",read(F+"/Big one.bin")==big)
ok("download",o.open(u+"/get/Big%20one.bin",timeout=60).read()==big if False else ask("GET","/dav/Big%20one.bin").data==big)
r=ask("GET","/dav/Big%20one.bin",Range="bytes=5000000-5000099"); ok("a part",r.status==206 and r.data==big[5000000:5000100],r.status)
for n in ("Año nuevo 🎉 日本.txt","a (2).txt","README",".hidden","x"*200+".txt"):
    r=ask("PUT","/dav/"+q(n),b"hello "+n.encode()); ok("put "+n[:20],r.status==201 and ask("GET","/dav/"+q(n)).data==b"hello "+n.encode(),r.status)
before=there()
for n in ("a:b.txt","README::$DATA","README:hidden","con","CON","nul.txt","COM1","lpt9.log","dot.","space ","q?.txt","s*r.txt","p|q","l<t>.txt",'"q".txt',"..\\up.txt","a\\b","aux.tar.gz"):
    r=ask("PUT","/dav/"+q(n,safe=""),b"no"); ok("refuses "+n,r.status in(400,403,404,409),r.status)
    r=ask("GET","/dav/"+q(n,safe="")); ok("doesn't give "+n,r.status in(400,403,404),(r.status,r.data[:40]))
ok("nothing came of bad names",there()==before,set(there())^set(before))
for n,want in (("C:\\x\\a?.txt","C__x_a_.txt"),("con","_con"),("Report: 1/2.txt",None),("end. ","end"),("nul.txt","_nul.txt")):
    was=set(there()); upload(n,b"tidy"); new=set(there())-was; ok("tidies "+n,len(new)==1 and (want is None or new=={want}),new)
# the web pages
for x in ("/files/","/calendar","/contacts","/photos","/settings","/trash","/style.css"): ok(x,o.open(u+x,timeout=60).status==200)
ok("bad name in a form","On Windows" in do("folder",**{"in":"","name":"a:b"})[1])
s,_=do("folder",**{"in":"","name":"Trips"}); ok("new folder",os.path.isdir(F+"/Trips"),s)
s,_=do("folder",**{"in":"","name":"trips"}); ok("same folder in other letters",s==409,s)
# moving
r=ask("MOVE","/dav/README",Destination=v+"/dav/readme"); ok("only other letters",r.status in(201,204) and "readme" in there() and "README" not in there(),(r.status,there()))
r=ask("MOVE","/dav/readme",Destination=v+"/dav/Trips/readme.md"); ok("into a folder",r.status==201 and os.path.exists(F+"/Trips/readme.md"),r.status)
r=ask("COPY","/dav/Trips",Destination=v+"/dav/Trips%20copy"); ok("copy a folder",r.status==201 and os.path.exists(F+"/Trips copy/readme.md"),r.status)
r=ask("MOVE","/dav/Trips",Destination=v+"/dav/Trips/inside"); ok("not into itself",r.status>=400 and os.path.exists(F+"/Trips/readme.md"),r.status)
r=ask("MOVE","/dav/Trips%20copy",Destination=v+"/dav/Trips"); ok("replaces a folder",r.status in(201,204,412,409),r.status)
r=ask("DELETE","/dav/a%20(2).txt"); ok("delete",r.status==204 and "a (2).txt" not in there(),r.status)
page=o.open(u+"/trash",timeout=60).read().decode(); ok("in the trash","a (2).txt" in page)
ids=re.findall(r"name='id' value='([0-9a-f-]+)'",page); s,_=do("trashed",id=ids,what="restore"); ok("out of the trash","a (2).txt" in there() and ids,(s,ids))
# replacing
def replace(n,data,**h): return ask("PUT","/dav/"+q(n),data,**h)
ok("replace",replace("a (2).txt",b"second").status==204 and read(F+"/a (2).txt")==b"second")
etag=ask("GET","/dav/a%20(2).txt").getheader("ETag"); ok("if unchanged",replace("a (2).txt",b"third",If_Match=etag).status==204 and read(F+"/a (2).txt")==b"third")
ok("if changed",replace("a (2).txt",b"fourth",If_Match=etag).status==412 and read(F+"/a (2).txt")==b"third")
f=open(F+"/a (2).txt","r+b"); f.write(b"THIRD"); f.flush()
r=replace("a (2).txt",b"while it is open"); now=read(F+"/a (2).txt"); print("open to write:",r.status,now[:20])
f.seek(0,2); f.write(b" and more"); f.close()
trash="".join(read(os.path.join(a,x)).decode("latin1") for a,_,b in os.walk(os.path.join(top,"data","users","emma","trash")) for x in b)
now=read(F+"/a (2).txt"); ok("what an open program writes stays",(r.status>=400 and now==b"THIRD and more") or (r.status==204 and now==b"while it is open" and "THIRD and more" in trash),(r.status,now,trash))
ok("then it can be replaced",replace("a (2).txt",b"fifth").status==204 and read(F+"/a (2).txt")==b"fifth")
f=open(F+"/a (2).txt","rb"); r=replace("a (2).txt",b"sixth"); d=f.read(); f.close(); print("open to read:",r.status); ok("open to read",(r.status==204 and read(F+"/a (2).txt")==b"sixth") or (r.status>=400 and read(F+"/a (2).txt")==b"fifth"),r.status)
# readers and writers at once
stop=time.time()+6; wrong=[]; count=[0,0]
def writer(k):
    i=0
    while time.time()<stop:
        i+=1; r=ask("PUT","/dav/busy.bin",bytes([k+i%50])*300_000); count[0]+=1
        if r.status not in(201,204): wrong.append(("put",r.status))
def reader():
    while time.time()<stop:
        r=ask("GET","/dav/busy.bin"); count[1]+=1
        if r.status==200 and (len(r.data)!=300_000 or len(set(r.data))!=1): wrong.append(("mixed",len(r.data)))
        elif r.status!=200: wrong.append(("get",r.status))
ask("PUT","/dav/busy.bin",b"a"*300_000)
t=[threading.Thread(target=writer,args=(k,)) for k in (60,120)]+[threading.Thread(target=reader) for _ in range(4)]
[x.start() for x in t]; [x.join() for x in t]; ok("readers and writers at once",not wrong,(len(wrong),wrong[:6])); print("at once:",count)
left=os.listdir(os.path.join(top,"data","users","emma","tmp")); ok("nothing left behind",not left,left[:5])
# names that are the same to Windows
r=ask("PUT","/dav/busy.bin",b"x",If_None_Match="*"); ok("it is there",r.status==412,r.status)
r=ask("PUT","/dav/BUSY.bin",b"x",If_None_Match="*"); ok("only its letters are different",r.status==(400 if real else r.status),r.status)
r=ask("MKCOL","/dav/TRIPS"); ok("the same with folders",r.status==(400 if real else r.status),r.status); ok("one folder",[x.lower() for x in there()].count("trips")==1)
# pictures, zips, links, search, editing, renaming
raw=b"".join(b"\0"+bytes((x*7+y)%256 for x in range(3*900)) for y in range(700)); piece=lambda n,d: struct.pack(">I",len(d))+n+d+struct.pack(">I",zlib.crc32(n+d))
upload("Sea.png",b"\x89PNG\r\n\x1a\n"+piece(b"IHDR",struct.pack(">IIBBBBB",900,700,8,2,0,0,0))+piece(b"IDAT",zlib.compress(raw))+piece(b"IEND",b""))
for _ in range(2): x=o.open(u+"/files/Sea.png?thumb=1",timeout=60); d=x.read(); ok("small picture",x.headers["Content-Type"]=="image/jpeg" and d[:2]==b"\xff\xd8" and len(d)>500,(x.headers["Content-Type"],len(d)))
ok("photos page",b"Sea.png" in o.open(u+"/photos",timeout=60).read())
import io,zipfile
z=zipfile.ZipFile(io.BytesIO(o.open(u+"/files/Trips?zip=1",timeout=60).read())); ok("a folder as zip",z.testzip() is None and any(n.endswith("readme.md") for n in z.namelist()),z.namelist())
s,page=do("share",at="Sea.png",days="7"); token=re.search(r"/s/([\w-]+)",page); ok("a link",token,s)
if token: x=urllib.request.build_opener(urllib.request.ProxyHandler({})).open(u+"/s/"+token.group(1)+"?raw=1",timeout=60); ok("for strangers",x.read()==read(F+"/Sea.png"),x.status)
ok("search",b"Sea.png" in o.open(u+"/search?q=sea",timeout=60).read())
do("note",**{"in":"","name":"List.txt"}); made=[x for x in there() if x.startswith("List")]; ok("a new note",made,there())
if made:
    page=o.open(u+"/edit/"+q(made[0]),timeout=60).read().decode(); s,_=do("save",at=made[0],etag=re.search(r"name='etag' value='([^']+)'",page).group(1).replace("&quot;",'"'),text="milk\r\nbread"); ok("save",read(F+"/"+made[0]) in (b"milk\nbread",b"milk\r\nbread"),(s,read(F+"/"+made[0])))
    s,_=do("rename",at=made[0],name="LIST.txt"); ok("rename to other letters",s==200 and ("LIST.txt" in there() or not real),(s,there()))
# calendar and contacts
ev="BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:x\r\nBEGIN:VEVENT\r\nUID:u1@x\r\nDTSTAMP:20260101T000000Z\r\nDTSTART:20260105T100000Z\r\nDTEND:20260105T110000Z\r\nSUMMARY:Dentist ñ\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n".encode()
home="/my/emma/calendars/"
r=ask("PROPFIND",home,Depth="1"); ok("calendars",r.status==207,r.status); cals=[x for x in re.findall(r"<D:href>([^<]+)</D:href>",r.data.decode()) if x.startswith(home) and x!=home]; print(cals)
if cals:
    r=ask("PUT",cals[0]+"u1.ics",ev,Content_Type="text/calendar"); ok("put an event",r.status==201,r.status); ok("get it",b"Dentist" in ask("GET",cals[0]+"u1.ics").data)
    r=ask("PUT",cals[0]+q("u1:x.ics"),ev.replace(b"u1@x",b"u1:x"),Content_Type="text/calendar"); print("an event with a colon in its name:",r.status,r.data[:200])
    ok("shown",b"Dentist" in o.open(u+"/calendar?day=2026-01-05",timeout=60).read() or b"Dentist" in o.open(u+"/calendar?d=2026-01-05",timeout=60).read())
    # every week at 10:00, before and after the clocks change on 29 March
    s,_=do("event",title="Swimming",from_day="2026-03-20",from_time="10:00",to_day="2026-03-20",to_time="11:00",repeats="week",interval="1",ends="count",count="4",cal="personal")
    r=ask("REPORT",cals[0],b'<C:calendar-query xmlns:D="DAV:" xmlns:C="urn:ietf:params:xml:ns:caldav"><D:prop><C:calendar-data/></D:prop><C:filter><C:comp-filter name="VCALENDAR"/></C:filter></C:calendar-query>',Depth="1",Content_Type="application/xml"); mine=[x for x in r.data.decode().split("<D:response>") if "Swimming" in x]
    zone=re.search(r"DTSTART;TZID=\"?([^:\"]+)\"?:20260320T100000",mine[0]) if mine else None; ok("in the time of here",zone and "TZID:"+zone.group(1) in mine[0] and "BEGIN:DAYLIGHT" in mine[0] and "FREQ=YEARLY" in mine[0],(s,mine[:1])); print("time zone:",zone and zone.group(1))
    page=o.open(u+"/calendar/list?from=2026-03-20",timeout=60).read().decode(); print(len(page),re.findall(r"\d\d:\d\d",page)[:12]); open(top+"/list.html","w",encoding="utf8").write(page)
vc=b"BEGIN:VCARD\r\nVERSION:3.0\r\nUID:c1\r\nFN:Zoe Lopez\r\nN:Lopez;Zoe;;;\r\nEND:VCARD\r\n"
r=ask("PROPFIND","/my/emma/contacts/",Depth="1"); books=[x for x in re.findall(r"<D:href>([^<]+)</D:href>",r.data.decode()) if x.startswith('/my/emma/contacts/') and x!='/my/emma/contacts/']; print(books)
if books: ok("put a contact",ask("PUT",books[0]+"c1.vcf",vc,Content_Type="text/vcard").status==201); ok("contacts page",b"Zoe" in o.open(u+"/contacts",timeout=60).read())
# time zone
page=o.open(u+"/calendar",timeout=60).read().decode(); ok("calendar page","<" in page)
# secrets of others
if real:
    a=subprocess.run(["icacls",os.path.join(top,"data")],capture_output=True,text=True).stdout; print(a); ok("only mine","Users:" not in a and "Everyone" not in a and "(I)" not in a,a)
    a=subprocess.run(["icacls",F+"\\busy.bin"],capture_output=True,text=True).stdout; print(a); ok("files too","Users:" not in a and "Everyone" not in a,a)
# broken connections, and killing it
for i in range(8):
    s=socket.create_connection(("127.0.0.1",port)); s.sendall(b"PUT /dav/part.bin HTTP/1.1\r\nHost: x\r\nAuthorization: Basic "+base64.b64encode(b"emma:long enough 1")+b"\r\nContent-Length: 5000000\r\n\r\n"+b"z"*200_000); s.close()
time.sleep(.6); ok("half an upload is none","part.bin" not in there()); left=os.listdir(os.path.join(top,"data","users","emma","tmp")); ok("and leaves nothing",not left,left[:5])
lost=[]
for i in range(4):
    sure={}; 
    def fill(k):
        j=0
        while True:
            j+=1; n=f"k{i}-{k}-{j%7}.txt"; d=f"{i} {k} {j} ".encode()*200
            try: r=ask("PUT","/dav/"+n,d)
            except Exception: return
            if r.status in(201,204): sure[n]=d
            else: lost.append((n,r.status))
    t=[threading.Thread(target=fill,args=(k,)) for k in range(4)]; [x.start() for x in t]; time.sleep(.8+i*.13); srv.end(); [x.join() for x in t]
    for n,d in sure.items():
        try: now=read(F+"/"+n)
        except OSError: now=None
        if now!=d and not (now and len(now)%len(now.split(b" ")[0]+b" ")>=0 and now[:len(now)//200]*200==now): lost.append((n,now and now[:20]))
    srv=Server()
ok("killed four times, nothing lost",not lost,lost[:5]); ok("starts again",srv.p.poll() is None and ask("GET","/dav/Big%20one.bin").data==big)
# command line
def run(*a):
    r=subprocess.run([*exe,*a],cwd=top,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,timeout=60); return r.returncode,r.stdout.decode("utf8","replace")
r=run("--data","other","--port",str(port)); print(r); ok("port in use",r[0]==1 and "port" in r[1],r)
if real:
    a=os.path.join(os.environ["TEMP"],"1_venacava.zip.c5f","venacava"); os.makedirs(a,exist_ok=True); shutil.copy(exe[0],a); r=subprocess.run([a+"\\venacava.exe","--port",str(port+5)],cwd=a,capture_output=True,text=True,timeout=20); print(r); ok("not from inside a zip",r.returncode==1 and "unpack" in r.stderr and os.listdir(a)==["venacava.exe"],os.listdir(a)); shutil.rmtree(os.path.dirname(a))
r=run("sync","--help"); print(r); ok("no sync yet",r[0]==1 and "Linux" in r[1],r)
srv.end(); r=run("password","emma","--data","data"); print(r); ok("new password",r[0]==0,r); pw=re.search(r"emma is: (\S+)",r[1])
# https
srv=Server("--https","home,localhost",p=port+1); print(srv.text())
import http.client as hc
ca=os.path.join(top,"data","https","authority.pem")
for low,high,name in ((ssl.TLSVersion.TLSv1_3,ssl.TLSVersion.TLSv1_3,"1.3"),(ssl.TLSVersion.TLSv1_2,ssl.TLSVersion.TLSv1_2,"1.2")):
    x=ssl.create_default_context(cafile=ca); x.minimum_version=low; x.maximum_version=high
    try:
        c=hc.HTTPSConnection("localhost",port+1,timeout=15,context=x); c.request("GET","/login"); r=c.getresponse(); n=len(r.read()); v=c.sock.version() if c.sock else name; c.close(); ok("https "+name,r.status==200 and n>500,r.status)
        big2=0
        if pw:
            c=hc.HTTPSConnection("localhost",port+1,timeout=30,context=x); c.request("GET","/dav/Big%20one.bin",headers={"Authorization":"Basic "+base64.b64encode(f"emma:{pw.group(1)}".encode()).decode()}); r=c.getresponse(); ok("a big file over https "+name,r.read()==big,r.status); c.close()
    except Exception as e: ok("https "+name,False,repr(e))
if real:
    for more in ([],["--tls-max","1.2"]):
        a=subprocess.run(["curl.exe","-sS","--ssl-no-revoke","--cacert",ca,*more,"-o","NUL","-w","%{http_code} %{ssl_verify_result}",f"https://localhost:{port+1}/login"],capture_output=True,text=True); print("Windows' own TLS",more,a.stdout,a.stderr); ok("Windows' own TLS "+"".join(more),a.stdout.startswith("200"),a.stderr)
    print(subprocess.run(["tasklist","/fi",f"PID eq {srv.p.pid}"],capture_output=True,text=True).stdout)
srv.end()
print(f"{done} checks, {len(bad)} wrong",bad); os._exit(1 if bad else 0)
