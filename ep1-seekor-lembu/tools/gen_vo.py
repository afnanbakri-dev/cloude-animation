import json, base64, urllib.request, os
K=open(os.environ.get("ELEVEN_KEY_FILE", os.path.expanduser("~/.el_key"))).read().strip()
V={"AMIR":"TU0cgcQ7DzW4dNE2DO2C","DAUS":"IKne3meq5aSn9XLyUdCD"}
M={"AMIR":"eleven_multilingual_v2","DAUS":"eleven_v3"}
S={"AMIR":{"stability":0.5,"similarity_boost":0.8,"style":0.2,"speed":1.12},"DAUS":{"stability":0.5}}
os.chdir(os.path.expanduser('~/vo'))
out={}
for lid,sc,who,txt in json.load(open('lines.json')):
    clean=txt.replace('*','')
    body=json.dumps({"text":clean,"model_id":M[who],"language_code":"ms","voice_settings":S[who]}).encode()
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[who]}/with-timestamps?output_format=mp3_44100_128",data=body,headers={"xi-api-key":K,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r,timeout=120))
    al=d.get("alignment") or d.get("normalized_alignment")
    if who=="DAUS":
        open("tmp.mp3","wb").write(base64.b64decode(d["audio_base64"]))
        os.system(f"ffmpeg -loglevel error -y -i tmp.mp3 -af atempo=1.12 -b:a 128k {lid}.mp3")
        for k in ("character_start_times_seconds","character_end_times_seconds"): al[k]=[x/1.12 for x in al[k]]
    else:
        open(f"{lid}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    out[lid]={"chars":al["characters"],"st":al["character_start_times_seconds"],"et":al["character_end_times_seconds"]}
    print(lid, len(clean), al["character_end_times_seconds"][-1])
json.dump(out,open('align.json','w'))
