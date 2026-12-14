# Vérifie les 8 pages et toutes les ressources internes (src, href, srcset, url() des CSS).
# Usage : python3 verifier-site.py https://domaine
import re, urllib.request, urllib.parse, ssl, sys
B=sys.argv[1].rstrip("/")
HOSTS={urllib.parse.urlparse(B).netloc, "www."+urllib.parse.urlparse(B).netloc}
pages=["/"]+["/%s/"%p for p in ["bois-chauffage-qualite-vente-gironde","conditions-generales-de-vente","contactez-jugla-combustibles-energie","fioul-domestique-livraison-gironde","gazole-non-routier-gnr-achat-livraison","mention-legales","politique-de-confidentialite"]]
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"verif"}),timeout=30); return r.status,r.read()
    except urllib.error.HTTPError as e: return e.code,b""
res={}; css=set()
def collect(url,body,ctype):
    t=body.decode("utf-8","replace")
    out=set()
    if ctype=="html":
        for m in re.findall(r'(?:src|href|data-src|poster)=["\']([^"\']+)',t): out.add(m)
        for m in re.findall(r'srcset=["\']([^"\']+)',t):
            for part in m.split(","): out.add(part.strip().split(" ")[0])
    for m in re.findall(r'url\(\s*["\']?([^"\')]+)',t): out.add(m)
    links=set()
    for m in out:
        m=m.replace("&#038;","&").replace("&amp;","&")
        if m.startswith(("data:","mailto:","tel:","javascript:","#")) or not m: continue
        a=urllib.parse.urljoin(url,m); p=urllib.parse.urlparse(a)
        if p.netloc not in HOSTS: continue
        links.add(urllib.parse.urlunparse(p._replace(fragment="")))
    return links
todo=set()
corps={}
for p in pages:
    s,b=get(B+p); res[B+p]=s; corps[p]=b.decode("utf-8","replace"); todo|=collect(B+p,b,"html")
seen=set(res)
while todo:
    u=todo.pop()
    if u in seen: continue
    seen.add(u); s,b=get(u); res[u]=s
    if s==200 and urllib.parse.urlparse(u).path.endswith(".css"): todo|=collect(u,b,"css")
bad={u:s for u,s in res.items() if s!=200}
ok=sum(1 for p in pages if res[B+p]==200)
print("::notice::%s : pages 200 = %d/%d, ressources testées = %d, hors 200 = %d"%(B,ok,len(pages),len(res),len(bad)))
for u,s in sorted(bad.items())[:8]: print("::error::%s %s"%(s,u))
# Adresse mail de contact (14/12/2026) : plus aucune adresse orange.fr ni trace de Comeo Digital.
MAIL="contact@jugla-combustibles.fr"
vieux=[p for p,t in corps.items() if "societe-ets-jugla@orange.fr" in t or "comeo" in t.lower()]
for p in vieux: print("::error::ancienne adresse (orange.fr ou Comeo Digital) encore servie sur %s"%p)
mail_ok=all(MAIL in corps[p] for p in ["/contactez-jugla-combustibles-energie/","/conditions-generales-de-vente/","/mention-legales/"])
print("::notice::adresse %s servie sur contact, CGV et mentions légales : %s ; pages avec l'ancienne adresse : %d"%(MAIL,"oui" if mail_ok else "NON",len(vieux)))
sys.exit(1 if bad or vieux or not mail_ok else 0)
