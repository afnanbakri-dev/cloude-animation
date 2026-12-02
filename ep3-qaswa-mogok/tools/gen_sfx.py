# Jana SFX + muzik latar dengan ElevenLabs (env ELEVENLABS_API_KEY). Fail sedia ada dilangkau.
import json, urllib.request, os, time
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
K=os.environ.get("ELEVENLABS_API_KEY") or open(os.environ["ELEVEN_KEY_FILE"]).read().strip()
SFX={
 "rope":("thick rope pulled tight and creaking under strain, a man grunting while tugging",2.0),
 "camel":("camel groaning lazily, low grumble, close up",1.8),
 "camelrise":("large camel standing up quickly from sand, hoof shuffle and short grunt",1.5),
 "elephant":("distant elephant trumpeting, ancient desert, slight reverb",2.5),
 "stomp":("heavy slow elephant footsteps thudding on sand, two steps",1.5),
 "beam":("holy light beam descending, bright airy choir-less shimmer swell",2.5),
 "scroll":("old parchment scroll unrolling, paper rustle",1.5),
 "crowd2":("murmuring crowd of men in desert, low worried voices, no words clear",4.0),
 "fuh":("soft breathy whoosh exhale, short",0.8),
}
os.makedirs('sfx',exist_ok=True)
for k,(txt,dur) in SFX.items():
    f=f"sfx/{k}.mp3"
    if os.path.exists(f): continue
    body=json.dumps({"text":txt,"duration_seconds":dur,"prompt_influence":0.5}).encode()
    for a in range(5):
        try:
            r=urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation",data=body,headers={"xi-api-key":K,"Content-Type":"application/json"})
            open(f,"wb").write(urllib.request.urlopen(r,timeout=180).read()); print('ok',k); break
        except Exception as e:
            print('retry',k,e); time.sleep(6*(a+1))
