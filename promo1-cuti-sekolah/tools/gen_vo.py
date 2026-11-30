# Jana suara ElevenLabs + timestamp. Key dibaca dari env ELEVENLABS_API_KEY (atau fail ELEVEN_KEY_FILE). Jangan commit key.
# Guna: python3 tools/gen_vo.py            (dari folder projek)
#       python3 tools/gen_vo.py --estimate (tiada key: anggar masa untuk pratonton babak)
import json, base64, urllib.request, os, sys, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
V={"AMIR":"TU0cgcQ7DzW4dNE2DO2C","DAUS":"IKne3meq5aSn9XLyUdCD"}
M={"AMIR":"eleven_multilingual_v2","DAUS":"eleven_v3"}
S={"AMIR":{"stability":0.5,"similarity_boost":0.8,"style":0.2,"speed":1.12},"DAUS":{"stability":0.5}}
L=json.load(open('tools/lines.json')); out={}
if '--estimate' in sys.argv:
    for lid,sc,who,txt in L:
        c=list(txt.replace('*','')); dt=1/15.5
        out[lid]={"chars":c,"st":[i*dt for i in range(len(c))],"et":[(i+1)*dt for i in range(len(c))],"est":True}
    json.dump(out,open('tools/align.json','w')); print('estimate written'); sys.exit()
K=os.environ.get("ELEVENLABS_API_KEY") or open(os.environ["ELEVEN_KEY_FILE"]).read().strip()
for lid,sc,who,txt in L:
    clean=txt.replace('*','')
    body=json.dumps({"text":clean,"model_id":M[who],"language_code":"ms","voice_settings":S[who]}).encode()
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[who]}/with-timestamps?output_format=mp3_44100_128",data=body,headers={"xi-api-key":K,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r,timeout=120))
    al=d.get("alignment") or d.get("normalized_alignment")
    if who=="DAUS":
        open("vo/tmp.mp3","wb").write(base64.b64decode(d["audio_base64"]))
        subprocess.run(["ffmpeg","-loglevel","error","-y","-i","vo/tmp.mp3","-af","atempo=1.12","-b:a","128k",f"vo/{lid}.mp3"],check=True)
        os.remove("vo/tmp.mp3")
        for k in ("character_start_times_seconds","character_end_times_seconds"): al[k]=[x/1.12 for x in al[k]]
    else:
        open(f"vo/{lid}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    out[lid]={"chars":al["characters"],"st":al["character_start_times_seconds"],"et":al["character_end_times_seconds"]}
    print(lid, len(clean), round(al["character_end_times_seconds"][-1],2))
json.dump(out,open('tools/align.json','w'))
