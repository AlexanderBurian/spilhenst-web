"""Downloads public reference sequences from NCBI and computes the facts used on the site."""
import json,re,sys,time,urllib.request
from pathlib import Path
D=Path(__file__).parent
REFS={"puc19":("L09137.2","pUC19",True),"pbr322":("J01749.1","pBR322",True),"phix174":("NC_001422.1","phiX174",True),"lambda":("NC_001416.1","Lambda phage",False)}
SITES={"EcoRI":"GAATTC","BamHI":"GGATCC","HindIII":"AAGCTT","NotI":"GCGGCCGC","XhoI":"CTCGAG","XbaI":"TCTAGA","PstI":"CTGCAG","SacI":"GAGCTC","NheI":"GCTAGC","SalI":"GTCGAC","KpnI":"GGTACC","BglII":"AGATCT","ApaI":"GGGCCC","SmaI":"CCCGGG"}
CUT={"EcoRI":1,"BamHI":1,"HindIII":1,"NotI":2,"XhoI":1,"XbaI":1,"PstI":5,"SacI":5,"NheI":1,"SalI":1,"KpnI":5,"BglII":1,"ApaI":5,"SmaI":3}
def gb(acc):
    f=D/f"{acc}.gb"
    if not f.exists():
        u=f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id={acc}&rettype=gbwithparts&retmode=text"
        f.write_bytes(urllib.request.urlopen(u,timeout=40).read()); time.sleep(.5)
    return f.read_text(encoding="utf-8",errors="replace")
out={}
for k,(acc,name,circ) in REFS.items():
    t=gb(acc); s=re.sub(r"[^a-z]","",t.split("ORIGIN",1)[1].split("//")[0]).upper(); n=len(s)
    sites={}
    for e,m in SITES.items():
        x=s+(s[:len(m)-1] if circ else ""); p=[i+1 for i in range(n) if x.startswith(m,i)]
        cuts=sorted((q-1+CUT[e])%n if circ else q-1+CUT[e] for q in p)
        if not cuts: fr=[n]
        elif circ: fr=[(cuts[(i+1)%len(cuts)]-c)%n or n for i,c in enumerate(cuts)]
        else: b=[0]+cuts+[n]; fr=[b[i+1]-b[i] for i in range(len(b)-1)]
        assert sum(fr)==n; sites[e]={"starts":p,"fragments":sorted(fr,reverse=True)}
    feats=[]
    for typ,loc,body in re.findall(r"^     (CDS|rep_origin|gene|promoter|misc_feature)\s+(\S+)\n((?:                     .*\n)*)",t,re.M):
        g=re.search(r'/(?:gene|label|product|note)="([^"]+)"',body); feats.append([typ,loc,re.sub(r"\s+"," ",g.group(1))[:60] if g else ""])
    out[k]={"accession":acc,"name":name,"circular":circ,"length":n,"gc":round(100*(s.count("G")+s.count("C"))/n,1),"counts":{b:s.count(b) for b in "ATGC"},"sites":sites,"features":feats[:40],"seq":s if n<6000 else None}
    print(name,acc,n,"bp GC",out[k]["gc"],{e:len(v["starts"]) for e,v in sites.items()}); print("   ",re.search(r"LOCUS.*",t).group(0)[:90],"|",feats[:6])
(D/"reference.json").write_text(json.dumps(out),encoding="utf-8")
