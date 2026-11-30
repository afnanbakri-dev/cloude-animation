import json,os,re
os.chdir(os.path.expanduser('~/vo'))
L=json.load(open('lines.json')); A=json.load(open('align.json'))
def words(lid,txt):
    clean=txt.replace('*',''); al=A[lid]; assert ''.join(al['chars'])==clean,(lid,''.join(al['chars']))
    res=[];pos=0;kw=False
    for tok in txt.split(' '):
        raw=tok; w=tok.replace('*','')
        startkw=tok.startswith('*') or kw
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
        end=w['w'][-1] in '.?!'
        if end or len(cur)>=3 or len(txt)>=16 or (w['w'][-1]==',' and len(txt)>=7):
            out.append(cur);cur=[]
    if cur:
        if out and len(' '.join(x['w'] for x in cur))<6: out[-1]+=cur
        else: out.append(cur)
    return out
dur={k:A[k]['et'][-1] for k in A}
info={l[0]:l for l in L}
W={l[0]:words(l[0],l[3]) for l in L}
def wt(lid,word): 
    for x in W[lid]:
        if x['w'].lower().startswith(word): return x['t0']
    raise Exception(word)
sc={};ln={};ev={}
t=0
def put(lid,at): ln[lid]=at; return at+dur[lid]
# s1
s=t; e=put('L1',s+0.15)+0.2; sc['s1']=(s,e-s); t=e
s=t; e=put('L2',s+0.8)+0.25; sc['s2']=(s,e-s); t=e
s=t; e=max(put('L3',s+0.8)+0.8,s+3.8); sc['s3']=(s,e-s); t=e
s=t; e=put('L4',s+0.8)+0.3; ev['slap4']=ln['L4']+wt('L4','tampar'); sc['s4']=(s,e-s); t=e
s=t; a=put('L5',s+0.15); ev['cut5']=a+0.15; e=put('L6',a+0.3)+0.25; sc['s5']=(s,e-s); t=e
s=t; e=put('L7',s+0.5)+0.9; ev['ctr6']=ln['L7']+wt('L7','helai'); sc['s6']=(s,e-s); t=e
s=t; e=put('L8',s+0.15)+0.3; ev['slap7']=ln['L8']+wt('L8','ambik'); sc['s7']=(s,e-s); t=e
s=t; e=put('L9',s+0.4); ev['mati8']=ln['L9']+wt('L9','mati'); e+=1.2; sc['s8']=(s,e-s); t=e
s=t; e=put('L10',s+0.4)+0.4; ev['lontar9']=ln['L10']+wt('L10','lontaran')-0.6; ev['sekarang9']=ln['L10']+wt('L10','sekarang'); sc['s9']=(s,e-s); t=e
s=t; e=put('L11',s+0.5)+0.5; sc['s10']=(s,e-s); t=e
s=t; e=put('L12',s+0.3)+2.6; sc['s11']=(s,e-s); t=e
total=round(t,2)
caps=[]
for lid,_,who,_ in L:
    cs=chunks(W[lid]); base=ln[lid]
    for i,c in enumerate(cs):
        t0=base+c[0]['t0']-0.05
        t1=base+cs[i+1][0]['t0']-0.05 if i+1<len(cs) else base+dur[lid]+0.3
        html=' '.join(f"<em>{x['w']}</em>" if x['kw'] else x['w'] for x in c).replace('</em> <em>',' ')
        caps.append(dict(t0=round(t0,3),t1=round(t1,3),who=who,html=html))
lines=[dict(id=l[0],who=l[2],scene=l[1],start=round(ln[l[0]],3),end=round(ln[l[0]]+dur[l[0]],3)) for l in L]
out=dict(total=total,scenes={k:[round(a,3),round(b,3)] for k,(a,b) in sc.items()},lines=lines,caps=caps,ev={k:round(v,3) for k,v in ev.items()})
json.dump(out,open('timing.json','w'),ensure_ascii=False)
print(total); print(out['scenes']); print(out['ev']); [print(c['t0'],c['html']) for c in caps[:12]]
