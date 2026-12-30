# family.py PORT PROGRAM...: earlier versions, and folders that people at home have in common. Runs on Linux and on Windows.
import atexit,base64,http.client,http.cookiejar,os,re,shutil,socket,subprocess,sys,threading,time,urllib.error,urllib.parse,urllib.request
sys.stdout.reconfigure(encoding='utf8',errors='replace'); port=int(sys.argv[1]); exe=sys.argv[2:]; real=os.name=="nt"
top=os.path.abspath("family"); shutil.rmtree(top,ignore_errors=True); os.makedirs(top)
bad=[]; done=0; u=f"http://127.0.0.1:{port}"; q=urllib.parse.quote; PW="long enough 1"
def ok(what,yes,more=""):
    global done; done+=1
    if not yes: bad.append(what); print("WRONG:",what,str(more)[:400],flush=True)
out=[]
def start():
    global p
    p=subprocess.Popen([*exe,"--data","data","--port",str(port)],cwd=top,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL); atexit.register(lambda x=p:x.poll() is None and x.kill())
    threading.Thread(target=lambda x=p:[out.append(l.decode("utf8","replace")) for l in x.stdout],daemon=True).start()
    for _ in range(150):
        try: socket.create_connection(("127.0.0.1",port),1).close(); break
        except OSError: time.sleep(.1)
    time.sleep(.5)
start(); code=re.search(r"code=([\w-]+)","".join(out)).group(1)
class Person:
    def __init__(s,name):
        s.name=name; s.o=urllib.request.build_opener(urllib.request.ProxyHandler({}),urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); s.o.addheaders=[("Origin",u)]; s.seal=""; s.F=os.path.join(top,"data","users",name,"files")
    def get(s,path):
        try: r=s.o.open(u+path,timeout=60); return r.status,r.read().decode("utf8","replace")
        except urllib.error.HTTPError as e: return e.code,e.read().decode("utf8","replace")
    def raw(s,path): r=s.o.open(u+path,timeout=60); return r.headers,r.read()
    def do(s,act,**f):
        f["seal"]=s.seal
        try: r=s.o.open(u+"/do/"+act,urllib.parse.urlencode(f,doseq=True).encode(),timeout=60); return r.status,r.read().decode("utf8","replace"),r.url
        except urllib.error.HTTPError as e: return e.code,e.read().decode("utf8","replace"),""
    def enter(s,path,**f): r=s.o.open(u+path,urllib.parse.urlencode({**f,"name":s.name,"password":PW}).encode(),timeout=60); s.seal=re.search(r"name='seal' value='([^']+)'",r.read().decode()).group(1)
    def ask(s,method,path,body=None,**h):
        c=http.client.HTTPConnection("127.0.0.1",port,timeout=60); head={"Authorization":"Basic "+base64.b64encode(f"{s.name}:{PW}".encode()).decode()}
        for k,v in h.items(): head[k.replace("_","-")]=v
        c.request(method,"/dav/"+path,body,head); r=c.getresponse(); r.data=r.read(); c.close(); return r
    def upload(s,where,name,data):
        b="xxBOUNDxx"; body=f'--{b}\r\nContent-Disposition: form-data; name="seal"\r\n\r\n{s.seal}\r\n--{b}\r\nContent-Disposition: form-data; name="file"; filename="'.encode()+name.encode()+b'"\r\n\r\n'+data+f"\r\n--{b}--\r\n".encode()
        try: return s.o.open(urllib.request.Request(u+"/upload/"+where,body,{"Content-Type":f"multipart/form-data; boundary={b}"}),timeout=100).status
        except urllib.error.HTTPError as e: return e.code
    def names(s,path=""): return sorted(urllib.parse.unquote(x.rstrip("/").split("/")[-1]) for x in re.findall(r"<(?:\w+:)?href>([^<]+)<",s.ask("PROPFIND",path,b"",Depth="1").data.decode())[1:])
    def past(s,path): return re.findall(r"/versions/[^'\"?]+\?at=(\d+)&(?:amp;)?download",s.get("/versions/"+path)[1])
emma=Person("emma"); emma.enter("/setup",code=code)
emma.do("user",name="noah",password=PW); noah=Person("noah"); noah.enter("/login")
read=lambda f: open(f,"rb").read()
# earlier versions
emma.do("folder",**{"in":"","name":"House"}); emma.do("folder",**{"in":"House","name":"Bills"})
for d in (b"one",b"two",b"two",b"three"): ok("put",emma.ask("PUT","House/Bills/"+q("plan ñ.txt"),d).status in(201,204))
P="House/Bills/"+q("plan ñ.txt"); ids=emma.past(P); ok("two versions",len(ids)==2,ids)
h,d=emma.raw(f"/versions/{P}?at={ids[0]}&download=1"); ok("download one",d==b"two" and "attachment" in h["Content-Disposition"],(d,dict(h)))
h,d=emma.raw(f"/versions/{P}?at={ids[1]}"); ok("look at one",d==b"one" and "inline" in (h["Content-Disposition"] or "inline"),(d,dict(h)))
c=emma.ask("GET",P); s,page,url=emma.do("version",at="House/Bills/plan ñ.txt",id=ids[1],what="back"); ok("bring back",s==200 and emma.ask("GET",P).data==b"one" and "ok=back" in url and "is again what it was" in page,(s,url)); ok("another mark after it",emma.ask("GET",P).getheader("ETag")!=c.getheader("ETag"))
ids=emma.past(P); ok("still two",len(ids)==2,ids); s,_,url=emma.do("version",at="House/Bills/plan ñ.txt",id=ids[1],what="gone"); ok("delete one",s==200 and len(emma.past(P))==1,(s,url))
for x in ("..","0","1/..","%2e%2e%2f1",ids[0]+"0"): ok("no version "+x,emma.get(f"/versions/{P}?at={x}")[0]==404)
page=emma.get("/files/"+P)[1]; ok("the page of the file tells","See 1 version" in page)
s,page,_=emma.do("save",at="House/Bills/plan ñ.txt",text="from the web"); 
if real: f=open(emma.F+"/House/Bills/plan ñ.txt","rb"); r=emma.ask("PUT",P,b"while it is read"); f.close(); ok("while it is read",r.status in(204,423,409,403,500),r.status); print("while it is read:",r.status)
r=emma.ask("MOVE","House",Destination=u+"/dav/Our%20house"); ok("folder gets another name",r.status==201); P=P.replace("House/","Our%20house/"); ok("versions came along",len(emma.past(P))>=1,emma.past(P))
r=emma.ask("PUT","save.tmp",b"by a program"); r=emma.ask("MOVE","save.tmp",Destination=u+"/dav/"+P); ok("saved by moving",r.status==204 and emma.ask("GET",P).data==b"by a program",r.status); n=len(emma.past(P)); ok("that is a version too",n>=2,n)
r=emma.ask("DELETE",P); ok("deleted",r.status==204); tid=re.findall(r"name='id' value='([0-9a-f-]+)'",emma.get("/trash")[1]); emma.do("trashed",id=tid,what="restore"); ok("back with its versions",emma.ask("GET",P).data==b"by a program" and len(emma.past(P))==n,(tid,emma.past(P)))
for i in range(40): emma.ask("PUT","often.txt",b"number %d"%i)
ok("not more than thirty",len(emma.past("often.txt"))==30,len(emma.past("often.txt")))
page=emma.get("/settings")[1]; ok("settings tell","earlier versions of your files" in page or "earlier version of your files" in page)
# folders in common
page=emma.get("/about/Our%20house")[1]; ok("a form to share","Share at home" in page and "noah" in page)
noah.do("folder",**{"in":"","name":"Our house"}); noah.ask("PUT","own.txt",b"own")
s,page,_=emma.do("common",at="Our house",**{"with":"noah","edit":"0"}); ok("shared",s==200 and "among their files" in page,s)
ok("it got a number",noah.names()==["Our house","Our house (2)","own.txt"],noah.names()); page=noah.get("/files/")[1]; ok("the list tells whose","Shared by emma, only to look at" in page); ok("and hers with whom","Shared with noah" in emma.get("/files/")[1])
O="Our%20house%20(2)/Bills/"+q("plan ñ.txt"); ok("noah reads",noah.ask("GET",O).data==b"by a program")
was=emma.ask("GET",P).data; before=emma.names("Our%20house/Bills/")
for m,path,body,h in (("PUT",O,b"no",{}),("PUT","Our%20house%20(2)/x",b"no",{}),("DELETE",O,None,{}),("DELETE","Our%20house%20(2)/Bills",None,{}),("MKCOL","Our%20house%20(2)/x",None,{}),("MOVE",O,None,{"Destination":u+"/dav/x"}),("COPY","own.txt",None,{"Destination":u+"/dav/"+O}),("MOVE","own.txt",None,{"Destination":u+"/dav/"+O}),("PROPPATCH",O,b'<propertyupdate xmlns="DAV:"><set><prop><x xmlns="y">1</x></prop></set></propertyupdate>',{})):
    r=noah.ask(m,path,body,**h); ok(f"only to look at: {m} {path}",r.status in(403,207) and b"200 OK" not in r.data,(r.status,r.data[:200]))
T="Our house (2)/Bills/plan ñ.txt"
for act,f in (("save",dict(at=T,text="no")),("rename",dict(at=T,name="x")),("pick",dict(pick=T,what="trash")),("folder",{"in":"Our house (2)","name":"x"}),("note",{"in":"Our house (2)","name":"x","text":"x"}),("place",dict(pick=T,what="move",here="1",to="")),("place",dict(pick="own.txt",what="move",here="1",to="Our house (2)")),("place",dict(pick="own.txt",what="copy",here="1",to="Our house (2)/Bills")),("share",dict(at=T,days="7")),("common",{"at":"Our house (2)/Bills","with":"emma","edit":"1"}),("version",dict(at=T,id=emma.past(P)[0],what="back")),("version",dict(at=T,id=emma.past(P)[0],what="gone"))):
    s,d,url=noah.do(act,**f); ok(f"only to look at: {act} {f}",s in(400,403,404,409),(s,url))
ok("upload refused",noah.upload("Our%20house%20(2)","x.txt",b"no")==403); ok("nothing changed",emma.ask("GET",P).data==was and emma.names("Our%20house/Bills/")==before)
ok("no versions for him","No earlier versions" in noah.get("/versions/"+O)[1] and noah.get(f"/versions/{O}?at={emma.past(P)[0]}")[0]==404)
ok("no way beside it",all(noah.get(x)[0]==404 for x in ("/files/Our%20house%20(2)/often.txt","/files/Our%20house%20(2)/../often.txt","/files/often.txt")))
ok("copy out of it",noah.ask("COPY",O,Destination=u+"/dav/copy.txt").status==201 and noah.ask("GET","copy.txt").data==was)
s,_,_=emma.do("common",at="Our house",**{"with":"noah","edit":"1"}); ok("he may change it now",noah.ask("PUT",O,b"by noah").status==204 and emma.ask("GET",P).data==b"by noah")
ok("versions for both",len(emma.past(P))==len(noah.past(O))>=3); ok("upload",noah.upload("Our%20house%20(2)","up.txt",b"up")==200 and "up.txt" in emma.names("Our%20house/"))
r=noah.ask("DELETE","Our%20house%20(2)/up.txt"); ok("into her trash",r.status==204 and "up.txt" in emma.get("/trash")[1] and "up.txt" not in noah.get("/trash")[1])
s,page,url=noah.do("pick",pick=T,what="trash"); undo=re.findall(r"name='id' value='([0-9a-f-]+)'",page); ok("he deletes",s==200 and "trash of whoever" in page and len(undo)==1,(s,url)); s,_,_=noah.do("restore",id=undo); ok("and undoes it",noah.ask("GET",O).data==b"by noah",s)
r=noah.ask("MOVE","Our%20house%20(2)",Destination=u+"/dav/own.txt/x"); ok("stays at the top",r.status in(403,409),r.status); r=noah.ask("MOVE","Our%20house%20(2)",Destination=u+"/dav/Our%20house/x"); ok("stays at the top",r.status==403,r.status)
r=noah.ask("MOVE","Our%20house%20(2)",Destination=u+"/dav/Emma"); ok("his name for it",r.status==201 and noah.names()==["Emma","Our house","copy.txt","own.txt"] and "Our house" in emma.names(),(r.status,noah.names()))
r=noah.ask("PUT","Emma",b"no"); ok("no file in its place",r.status in(403,405,409),r.status); r=noah.ask("MKCOL","Emma"); ok("no folder in its place",r.status==405,r.status)
if real: r=noah.ask("PUT","EMMA/x.txt",b"x"); ok("other letters are the same folder",r.status in(201,204) and "x.txt" in emma.names("Our%20house/"),r.status)
ok("zip",noah.do("pick",pick="Emma",what="zip")[0]==200); ok("search",'plan ñ' in noah.get("/search?q=plan")[1]); ok("photos",noah.get("/photos")[0]==200)
page=noah.get("/links")[1]; ok("the page of what is shared","Shared with you" in page); ok("hers","You share at home" in emma.get("/links")[1])
emma.do("rename",at="Our house",name="Home"); ok("still there after she renames it",noah.ask("GET","Emma/Bills/"+q("plan ñ.txt")).data==b"by noah")
emma.do("pick",pick="Home",what="trash"); ok("gone with hers",noah.names()==["Our house","copy.txt","own.txt"],noah.names()); emma.do("folder",**{"in":"","name":"Home"}); ok("a new one isn't shared",noah.names()==["Our house","copy.txt","own.txt"]); 
tid=re.findall(r"name='id' value='([0-9a-f-]+)'",emma.get("/trash")[1]); emma.do("trashed",id=tid,what="restore"); ok("back with hers","Emma" in noah.names() and noah.ask("GET","Emma/Bills/"+q("plan ñ.txt")).data==b"by noah",(noah.names(),emma.names()))
p.kill(); p.wait(); start(); ok("after a restart",noah.ask("GET","Emma/Bills/"+q("plan ñ.txt")).data==b"by noah")
r=noah.ask("DELETE","Emma"); ok("he leaves",r.status==204 and "Emma" not in noah.names() and "Home (2)" in emma.names(),(r.status,noah.names(),emma.names())); ok("nothing is lost",emma.ask("GET","Home%20(2)/Bills/"+q("plan ñ.txt")).data==b"by noah")
# both write at once
emma.do("common",at="Home (2)",**{"with":"noah","edit":"1"}); stop=time.time()+4; wrong=[]; count=[0,0]
def write(who,path,k):
    i=0
    while time.time()<stop:
        i+=1; r=who.ask("PUT",path+"/busy.bin",bytes([k+i%50])*100_000); count[0]+=1
        if r.status not in(201,204): wrong.append(r.status)
def look(who,path):
    while time.time()<stop:
        r=who.ask("GET",path+"/busy.bin"); count[1]+=1
        if r.status!=404 and (r.status!=200 or len(r.data)!=100_000 or len(set(r.data))!=1): wrong.append((r.status,len(r.data)))
t=[threading.Thread(target=write,args=x) for x in ((emma,"Home%20(2)",40),(noah,"Home%20(2)",100))]+[threading.Thread(target=look,args=x) for x in ((emma,"Home%20(2)"),(noah,"Home%20(2)"))]
[x.start() for x in t]; [x.join() for x in t]; print("at once:",count); ok("both at once",not wrong,wrong[:5]); ok("thirty of them",len(emma.past("Home%20(2)/busy.bin"))==30 and all(len(set(emma.raw(f"/versions/Home%20(2)/busy.bin?at={x}")[1]))==1 for x in emma.past("Home%20(2)/busy.bin")))
ok("nothing left behind",not os.listdir(emma.F+"/../tmp") and not os.listdir(noah.F+"/../tmp"))
s,_,_=emma.do("unuser",name="noah",password=PW); ok("an account goes",s==200 and "You share at home" not in emma.get("/links")[1],s)
s,_,_=emma.do("forget"); ok("no earlier versions left",s==200 and not emma.past("often.txt"),s)
print("".join(out)[-300:] if "panic" in "".join(out) else ""); print(f"{done} checks, {len(bad)} wrong",bad); p.kill(); os._exit(1 if bad else 0)
