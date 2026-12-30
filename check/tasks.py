# tasks.py PORT PROGRAM...: tasks on the pages, and by CalDAV as devices see them.
import os,sys,datetime,html
src=open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),"family.py"),encoding="utf8").read().split("# earlier versions")[0]; exec(src.replace('os.path.abspath("family")','os.path.abspath("tasks")'))
def dav(method,path,body=None,**h):
    c=http.client.HTTPConnection("127.0.0.1",port,timeout=60); head={"Authorization":"Basic "+base64.b64encode(f"emma:{PW}".encode()).decode()}
    for k,v in h.items(): head[k.replace("_","-")]=v
    c.request(method,path,body,head); r=c.getresponse(); r.data=r.read().decode("utf8","replace"); c.close(); return r
page=emma.get("/calendar/tasks"); ok("an empty list",page[0]==200 and "Nothing left to do" in page[1]); cal=re.search(r"name='cal' value='([^']+)'",page[1]).group(1)
C=None
for guess in (f"/my/emma/calendars/{cal}/",f"/my/emma/calendar/{cal}/",f"/my/emma/cal/{cal}/",f"/my/emma/{cal}/"):
    if dav("PROPFIND",guess,b"",Depth="0").status==207: C=guess
print("collection:",C)
def files(): return {x:dav("GET",x).data for x in re.findall(r"href>([^<]+\.ics)<",dav("PROPFIND",C,b"",Depth="1").data)}
today=datetime.date.today(); day=lambda n:(today+datetime.timedelta(n)).isoformat(); short=lambda n:day(n).replace("-","")
def groups():
    t=emma.get("/calendar/tasks")[1]; out={}
    for name,body in re.findall(r"<h2 class='month'>([^<]+)</h2>(.*?)</ul>",t,re.S): out[name]=[html.unescape(x) for x in re.findall(r"aria-label='Mark as done: ([^']*)'",body)]
    out["Done"]=[html.unescape(x) for x in re.findall(r"aria-label='Not done yet: ([^']*)'",t)]; return out
def add(title,**f): return emma.do("task",cal=cal,title=title,**f)
s,p1,url=add("Buy <milk> & 'bread'"); ok("quick, without a date",s==200 and url.endswith("/calendar/tasks?ok=saved") and groups()=={"No date":["Buy <milk> & 'bread'"],"Done":[]},(s,url,groups()))
add("Pay the rent",due_day=day(-2)); add("Call Noah",due_day=day(0)); add("Dentist",due_day=day(5),due_time="09:30",priority="1",reminder="60",notes="Bring\nthe card"); add("Bins",due_day=day(0),repeats="week",interval="1",weekday=str(today.weekday()),ends="never",reminder="none")
g=groups(); ok("in their places",g["Overdue"]==["Pay the rent"] and sorted(g["Today"])==["Bins","Call Noah"] and g["Coming"]==["Dentist"],g)
f=files(); ok("five files",len(f)==5,list(f)); d=next(x for x in f.values() if "Dentist" in x); ok("what devices get",all(x in d for x in ("BEGIN:VTODO","PRIORITY:1","STATUS:NEEDS-ACTION","TRIGGER;RELATED=END:-PT1H")) and "DUE" in d and "DTSTART" not in d.split("BEGIN:VTODO")[1] and "VEVENT" not in d,d)
def link(title): return re.search(r"value='([^']+)' aria-label='(?:Mark as done|Not done yet): %s'"%re.escape(title),emma.get("/calendar/tasks")[1]).group(1)
s,t,url=emma.do("tick",done=link("Call Noah")); ok("done",s==200 and "ok=done" in url and groups()["Done"]==["Call Noah"] and "Call Noah" not in groups()["Today"],(s,url,groups())); d=next(x for x in files().values() if "Call Noah" in x); ok("done for devices",all(x in d for x in ("STATUS:COMPLETED","PERCENT-COMPLETE:100","\nCOMPLETED:")),d)
emma.do("tick",done=link("Call Noah")); ok("twice is once",next(x for x in files().values() if "Call Noah" in x)==d); emma.do("tick",open=link("Call Noah")); ok("not done after all","Call Noah" in groups()["Today"])
s,t,url=emma.do("tick",done=link("Bins")); g=groups(); ok("the next week","ok=next" in url and "Bins" in g["Coming"] and "Bins" not in g["Done"],(url,g)); undo=re.findall(r"name='id' value='([0-9a-f-]+)'",t); ok("a way back",len(undo)==1,undo); s,_,url=emma.do("restore",id=undo); ok("undone","Bins" in groups()["Today"] and len(files())==5,(s,url,groups()))
L=link("Dentist"); s,form=emma.get("/calendar/edit/"+L); ok("the form",s==200 and f'value="{day(5)}"' in form and 'value="09:30"' in form and "Bring" in form,(s,form[-2500:])); etag=re.search(r"name='etag' value='([^']*)'",form).group(1)
base=dict(file=L.split("/")[1],old_cal=cal,cal=cal,etag=etag,priority="5",reminder="60",repeats="never",notes="Bring\r\nthe card")
s,t,url=emma.do("task",title="Dentist, again",due_day=day(6),due_time="10:00",**base); ok("changed",s==200 and "ok=saved" in url and "Dentist, again" in groups()["Coming"],(s,url)); d=next(x for x in files().values() if "Dentist" in x); ok("only what is different","PRIORITY:5" in d and "TRIGGER;RELATED=END:-PT1H" in d and d.count("VALARM")==2,d)
s,t,url=emma.do("task",title="Too late",due_day=day(6),**base); ok("changed elsewhere",s==409 and "changed elsewhere" in t and "Too late" in t,s)
for f,want in ((dict(title=""),"Give it a title"),(dict(title="x",due_time="10:00"),"date is missing"),(dict(title="x",due_day="2026-02-31"),"date is missing"),(dict(title="x",due_day=day(1),due_time="99"),"written like"),(dict(title="x",repeats="day",interval="1",ends="never"),"needs a date"),(dict(title="x",reminder="30"),"needs a date"),(dict(title="x",due_day=day(3),repeats="day",interval="1",ends="until",until=day(1)),"before the first")):
    s,t,_=emma.do("task",cal=cal,**f); ok(f"refuses {f}",s==400 and want in t,(s,re.findall(r"role='alert'[^>]*>(.*?)<",t)))
ok("nothing came of it",len(files())==5)
# from a device
n=dav("PUT",C+"phone.ics",f"BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Phone//EN\r\nBEGIN:VTODO\r\nUID:phone\r\nSUMMARY:From the phone\r\nX-APPLE-SORT-ORDER:7\r\nRELATED-TO;RELTYPE=PARENT:none\r\nDTSTART:{short(1)}T080000Z\r\nDUE:{short(1)}T080000Z\r\nRRULE:FREQ=DAILY;COUNT=2\r\nBEGIN:VALARM\r\nUID:a\r\nACTION:DISPLAY\r\nTRIGGER;VALUE=DATE-TIME:{short(1)}T074500Z\r\nEND:VALARM\r\nEND:VTODO\r\nEND:VCALENDAR\r\n",Content_Type="text/calendar").status; ok("a device puts one",n==201,n)
sync=dav("PROPFIND",C,b'<propfind xmlns="DAV:"><prop><sync-token/></prop></propfind>',Depth="0").data; ok("it is there","From the phone" in groups()["Coming"],groups()); s,t,url=emma.do("tick",done=f"{cal}/phone.ics",back="page"); d=dav("GET",C+"phone.ics").data; ok("ticked here","ok=next" in url and "/calendar/event/" in url and f"DUE:{short(2)}T080000Z" in d and "COUNT=1" in d and f"TRIGGER;VALUE=DATE-TIME:{short(2)}T074500Z" in d and "X-APPLE-SORT-ORDER:7" in d,(url,d))
ok("devices hear of it",dav("PROPFIND",C,b'<propfind xmlns="DAV:"><prop><sync-token/></prop></propfind>',Depth="0").data!=sync)
emma.do("tick",done=f"{cal}/phone.ics"); d=dav("GET",C+"phone.ics").data; ok("the last one","STATUS:COMPLETED" in d and "RRULE" not in d and "From the phone" in groups()["Done"],d)
s,t=emma.get(f"/calendar/event/{cal}/phone.ics"); ok("its page",s==200 and "Not done yet" in t and "Tasks" in t)
for x in ("/calendar",f"/calendar/list?from={day(0)}","/calendar/search?q=dentist",f"/calendar?day={day(6)}","/calendar/tasks/new","/calendar/calendars"): s,t=emma.get(x); ok(x,s==200 and ("q=" not in x or "Dentist" in t),s)
s,t,url=emma.do("unevent",cal=cal,file="phone.ics",what="all"); ok("deleted","/calendar/tasks" in url and "phone" not in "".join(groups()["Done"]),url)
emma.do("event",cal=cal,title="Dinner",from_day=day(0),from_time="20:00",to_day=day(0),to_time="21:00",repeats="never",reminder="none"); E=[x for x in files() if "Dinner" in dav("GET",x).data][0].split("/")[-1]
ok("an event is no task",emma.do("tick",done=f"{cal}/{E}")[0]==404 and emma.do("task",title="x",file=E,old_cal=cal,cal=cal,etag="")[0]==404 and "Dinner" not in str(groups())); ok("nor a task an event",emma.do("event",title="x",**{**base,"from_day":day(0),"to_day":day(0),"from_time":"1:00","to_time":"2:00"})[0]==404)
for x in ("","a","a/b/c","../x","..%2f/x",f"{cal}/no.ics"): ok("bad tick "+x,emma.do("tick",done=x or "/")[0] in(400,404))
s=urllib.request.Request(u+"/do/tick",urllib.parse.urlencode({"done":link("Bins")}).encode()); 
try: r=emma.o.open(s).status
except urllib.error.HTTPError as e: r=e.code
ok("not without the seal",r==403,r)
# many
t=time.time(); [dav("PUT",C+f"m{i}.ics",f"BEGIN:VCALENDAR\r\nVERSION:2.0\r\nBEGIN:VTODO\r\nUID:m{i}\r\nSUMMARY:Many {i}\r\n{'STATUS:COMPLETED' if i%2 else 'PRIORITY:%d'%(i%10)}\r\nEND:VTODO\r\nEND:VCALENDAR\r\n") for i in range(600)]; print("600 put in",round(time.time()-t,2)); t=time.time(); g=groups(); print("list of 605 in",round(time.time()-t,3)); ok("many",len(g["No date"])==301 and len(g["Done"])==50,{k:len(v) for k,v in g.items()})
ok("the urgent ones first",g["No date"][0].startswith("Many") and int(g["No date"][0].split()[1])%10==2,g["No date"][:3])
print(f"{done} checks, {len(bad)} wrong",bad); p.kill(); os._exit(1 if bad else 0)
