# Kira masa babak & caption dari tools/align.json -> timing.json
import json,os,re
TAG=re.compile(r"\[[^\]]*\]\s*")
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
L=[[a,b,c,TAG.sub('',d)] for a,b,c,d in json.load(open('tools/lines.json'))]; A=json.load(open('tools/align.json'))
def words(lid,txt):
    clean=txt.replace('*',''); al=A[lid]; assert ''.join(al['chars'])==clean,(lid,''.join(al['chars']))
    res=[];pos=0;kw=False
    for tok in txt.split(' '):
        w=tok.replace('*','')
        if tok.startswith('*'): kw=True
        is_kw=kw
        if tok.rstrip('?,.!').endswith('*'): kw=False
        i=clean.index(w,pos); pos=i+len(w)
        res.append(dict(w=w,kw=is_kw,t0=al['st'][i],t1=al['et'][i+len(w)-1]))
    return res
def chunks(ws):
    out=[];cur=[]
    for i,w in enumerate(ws):
        cur.append(w); txt=' '.join(x['w'] for x in cur)
        nxt=ws[i+1] if i+1<len(ws) else None
        if nxt and w['kw'] and nxt['kw'] and w['w'][-1] not in ',.?!': continue
        if w['w'][-1] in '.?!' or len(cur)>=3 or len(txt)>=16 or (w['w'][-1]==',' and len(txt)>=7):
            out.append(cur);cur=[]
    if cur:
        if out and len(' '.join(x['w'] for x in cur))<6: out[-1]+=cur
        else: out.append(cur)
    return out
dur={k:A[k]['et'][-1] for k in A}
W={l[0]:words(l[0],l[3]) for l in L}
def wt(lid,word):
    for x in W[lid]:
        if x['w'].lower().startswith(word): return x['t0']
    raise Exception(word)
# (scene, lead-in, gap antara dialog, ekor, tempoh minimum)
PLAN=[("s1",.1,0,.15,3.0),("s2",.15,0,.15,3.0),("s3",.15,0,.3,2.4),("s4",.15,0,.15,4.0),("s5",.15,0,.2,4.0),("s6",.1,.1,.15,4.0),
      ("s7",.25,.35,.6,4.0),("s8",.15,.1,.15,3.5),("s9",.15,0,.25,4.0),("s10",.2,.15,.3,4.0),("s11",.2,.1,.3,5.0),("s12",.15,.1,1.4,5.0)]
by={}
for l in L: by.setdefault(l[1],[]).append(l[0])
sc={};ln={};t=0
for s,lead,gap,tail,mn in PLAN:
    a=t+lead
    for i,lid in enumerate(by[s]):
        ln[lid]=a; a+=dur[lid]+gap
    e=max(a-gap+tail,t+mn); sc[s]=(t,e-t); t=e
ev={'duduk5':ln['L5']+wt('L5','duduk'),'degil':ln['L6']+wt('L6','al-qaswa'),'daus7':ln['L7'],'gajah11':ln['L11'],'tahan':ln['L11']+wt('L11','tahan'),'bangun12':ln['L12']+wt('L12','terus'),'perjanjian':ln['L13']+wt('L13','perjanjian'),'kemenangan':ln['L13']+wt('L13','kemenangan'),'eh16':ln['L16'],'unta17':ln['L17']+wt('L17','unta,'),'kuda':ln['L17']+wt('L17','kuda'),'rusa':ln['L17']+wt('L17','rusa'),'merak':ln['L17']+wt('L17','merak'),'macam':ln['L17']+wt('L17','macam'),'makkah4':ln['L4']+wt('L4','makkah'),'umrah':ln['L4']+wt('L4','buat')}
total=round(t,2)
caps=[]
for lid,_,who,_ in L:
    cs=chunks(W[lid]); base=ln[lid]
    for i,c in enumerate(cs):
        t0=base+c[0]['t0']-0.05
        t1=base+cs[i+1][0]['t0']-0.05 if i+1<len(cs) else base+dur[lid]+0.25
        html=' '.join(f"<em>{x['w']}</em>" if x['kw'] else x['w'] for x in c).replace('</em> <em>',' ')
        caps.append(dict(t0=round(t0,3),t1=round(t1,3),who=who,html=html))
lines=[dict(id=l[0],who=l[2],scene=l[1],start=round(ln[l[0]],3),end=round(ln[l[0]]+dur[l[0]],3)) for l in L]
json.dump(dict(total=total,scenes={k:[round(a,3),round(b,3)] for k,(a,b) in sc.items()},lines=lines,caps=caps,ev={k:round(v,3) for k,v in ev.items()},estimate=bool(A['L1'].get('est'))),open('timing.json','w'))
print('total',total)
