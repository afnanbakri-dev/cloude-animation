import json, base64, urllib.request, os
K=open(os.environ.get("ELEVEN_KEY_FILE", os.path.expanduser("~/.el_key"))).read().strip()
V={"AMIR":"nPczCjzI2devNBz1zQrb","DAUS":"IKne3meq5aSn9XLyUdCD"}
S={"AMIR":{"stability":0.55,"similarity_boost":0.75,"style":0.25},"DAUS":{"stability":0.4,"similarity_boost":0.75,"style":0.45}}
os.chdir(os.path.expanduser('~/vo'))
out={}
for lid,sc,who,txt in json.load(open('lines.json')):
    clean=txt.replace('*','')
    body=json.dumps({"text":clean,"model_id":"eleven_multilingual_v2","language_code":"ms","voice_settings":S[who]}).encode()
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[who]}/with-timestamps?output_format=mp3_44100_128",data=body,headers={"xi-api-key":K,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r,timeout=120))
    open(f"{lid}.mp3","wb").write(base64.b64decode(d["audio_base64"]))
    al=d.get("alignment") or d.get("normalized_alignment")
    out[lid]={"chars":al["characters"],"st":al["character_start_times_seconds"],"et":al["character_end_times_seconds"]}
    print(lid, len(clean), al["character_end_times_seconds"][-1])
json.dump(out,open('align.json','w'))
