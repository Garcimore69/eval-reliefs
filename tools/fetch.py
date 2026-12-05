import os, urllib.parse, urllib.request, time
os.makedirs("candidats", exist_ok=True)
out=[]
for i,l in enumerate(open("tools/candidats.txt",encoding="utf-8").read().splitlines()):
    if not l.strip(): continue
    r,f=l.split("|",1)
    url="https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(f.replace(" ","_"))+"?width=800"
    dst=f"candidats/{i:03d}.jpg"
    try:
        req=urllib.request.Request(url,headers={"User-Agent":"eval-reliefs-school-quiz/1.0 (github.com/Garcimore69/eval-reliefs)"})
        data=urllib.request.urlopen(req,timeout=60).read()
        open(dst,"wb").write(data); st=f"ok {len(data)}"
    except Exception as e:
        st=f"ERR {e}"
    out.append(f"{i:03d}|{r}|{f}|{st}")
    time.sleep(1)
open("candidats/index.txt","w",encoding="utf-8").write("\n".join(out)+"\n")
