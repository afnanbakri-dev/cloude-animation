# Jana suara ElevenLabs + timestamp. Key dibaca dari env ELEVENLABS_API_KEY (atau fail ELEVEN_KEY_FILE). Jangan commit key.
# Guna: python3 tools/gen_vo.py            (dari folder projek)
#       python3 tools/gen_vo.py --estimate (tiada key: anggar masa untuk pratonton babak)
import json, base64, urllib.request, os, sys, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
V={"AMIR":"TU0cgcQ7DzW4dNE2DO2C","DAUS":"NHFTLozDZneDWyQjRGAO"}  # Amir = narrator hijrah, Daus = Ashraf (Melayu Malaysia, shared library)
M={"AMIR":"eleven_v3","DAUS":"eleven_v3"}
S={"AMIR":{"stability":0.0,"similarity_boost":0.8},"DAUS":{"stability":0.0,"similarity_boost":0.8}}  # v3 Creative = paling banyak intonasi
TEMPO={"AMIR":1.1,"DAUS":1.08}
import re
TAG=re.compile(r"\[[^\]]*\]\s*")
L=json.load(open('tools/lines.json')); out={}
if '--estimate' in sys.argv:
    for lid,sc,who,txt in L:
        c=list(TAG.sub('',txt).replace('*','')); dt=1/15.5
        out[lid]={"chars":c,"st":[i*dt for i in range(len(c))],"et":[(i+1)*dt for i in range(len(c))],"est":True}
    json.dump(out,open('tools/align.json','w')); print('estimate written'); sys.exit()
ONLY=sys.argv[sys.argv.index('--only')+1].split(',') if '--only' in sys.argv else None
if ONLY: out=json.load(open('tools/align.json'))
K=os.environ.get("ELEVENLABS_API_KEY") or open(os.environ["ELEVEN_KEY_FILE"]).read().strip()
for lid,sc,who,txt in L:
    if ONLY and lid not in ONLY: continue
    clean=TAG.sub('',txt).replace('*','')   # teks caption (tanpa tag emosi)
    spoken=txt.replace('*','')              # teks dihantar (dengan tag emosi v3)
    body=json.dumps({"text":spoken,"model_id":M[who],"language_code":"ms","voice_settings":S[who]}).encode()
    for attempt in range(4):
        try:
            r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[who]}/with-timestamps?output_format=mp3_44100_128",data=body,headers={"xi-api-key":K,"Content-Type":"application/json"})
            d=json.load(urllib.request.urlopen(r,timeout=180)); break
        except Exception as e:
            print('retry',lid,e); import time; time.sleep(5*(attempt+1))
    al=d.get("alignment") or d.get("normalized_alignment")
    ch,st,et=al["characters"],al["character_start_times_seconds"],al["character_end_times_seconds"]
    full=''.join(ch); keep=[True]*len(ch)
    for m in TAG.finditer(full):
        for i in range(m.start(),m.end()): keep[i]=False
    ch=[c for c,k in zip(ch,keep) if k]; st=[x for x,k in zip(st,keep) if k]; et=[x for x,k in zip(et,keep) if k]
    tp=TEMPO[who]
    open("vo/tmp.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo/tmp.mp3","-af",f"atempo={tp},silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02","-b:a","128k",f"vo/{lid}.mp3"],check=True)
    os.remove("vo/tmp.mp3")
    # anjak masa jika senyap awal dibuang
    lead=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"vo/{lid}.mp3"],capture_output=True,text=True).stdout)
    tot=(al["character_end_times_seconds"][-1])/tp
    shift=max(0,tot-lead) if lead<tot else 0
    st=[max(0,x/tp-shift) for x in st]; et=[max(0,x/tp-shift) for x in et]
    out[lid]={"chars":ch,"st":st,"et":et}
    print(lid, len(clean), round(et[-1],2), 'shift',round(shift,2))
json.dump(out,open('tools/align.json','w'))
