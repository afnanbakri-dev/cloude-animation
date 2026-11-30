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
PLAN=[("s1",.15,0,.25,3.0),("s2",1.0,0,.2,4.2),("s3",.5,.12,.35,3.6),("s4",.3,0,.3,4.6),("s5",.3,0,.4,4.0),("s5b",.3,0,.6,4.8),
      ("s6",.25,0,.35,5.0),("s7",.3,0,.45,4.8),("s8",.35,0,.5,4.4),("s9",.3,.15,.4,4.6),("s10",.3,0,.9,3.4),("s11",.35,0,2.4,6.5)]
by={}
for l in L: by.setdefault(l[1],[]).append(l[0])
sc={};ln={};t=0
for s,lead,gap,tail,mn in PLAN:
    a=t+lead
    for i,lid in enumerate(by[s]):
        ln[lid]=a; a+=dur[lid]+gap
    e=max(a-gap+tail,t+mn); sc[s]=(t,e-t); t=e
ev={'kerja3':ln['L4'], 'rm20':ln['L7']+wt('L7','dua'), 'ikan7':ln['L8']+wt('L8','dapat'), 'kg':ln['L6b']+wt('L6b','empat'), 'mainan':ln['L6b']+wt('L6b','banyak')}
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
