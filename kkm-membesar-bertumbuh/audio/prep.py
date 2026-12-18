import numpy as np, subprocess, sys
SR=48000
def load(fn):
    raw=subprocess.run(['ffmpeg','-v','error','-i',fn,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
def tighten(x,maxgap,keep=.22):
    hop=int(SR*.01); n=len(x)//hop
    db=20*np.log10(np.sqrt(np.mean(x[:n*hop].reshape(n,hop)**2,1))+1e-9)
    loud=db>max(db.max()-36,-50); idx=np.where(loud)[0]; a,b=max(0,idx[0]-3),min(n,idx[-1]+12)
    segs=[];i=a;cur=a
    while i<b:
        if not loud[i]:
            j=i
            while j<b and not loud[j]: j+=1
            if (j-i)*.01>maxgap and j<b:
                k=int(keep/.01); segs.append((cur,i+k//2)); cur=j-k//2
            i=j
        else: i+=1
    segs.append((cur,b))
    return np.concatenate([x[s*hop:e*hop] for s,e in segs])
gaps={'v1':.3,'v7':.3,'v8':.3}
for v in ['v1','v2','v3','v4','v5','v6','v7','v8']:
    y=tighten(load(v+'.mp3'),gaps.get(v,.4))
    (y*32767).astype(np.int16).tofile(v+'.raw')
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i',v+'.raw','-af','atempo=1.08','-ar',str(SR),v+'_t.wav'],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v+'_t.wav'],capture_output=True,text=True).stdout)
    print(v,round(d,2))
