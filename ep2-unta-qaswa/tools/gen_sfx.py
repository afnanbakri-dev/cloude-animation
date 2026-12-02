# Jana SFX + muzik latar dengan ElevenLabs (env ELEVENLABS_API_KEY). Fail sedia ada dilangkau.
import json, urllib.request, os, time
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
K=os.environ["ELEVENLABS_API_KEY"]
SFX={
 "crowd":("excited crowd of men and children cheering and calling out in a dusty old town street, joyful welcome, no music",5.0),
 "bells":("camel walking slowly on sand, soft hoof steps with small brass bells jingling",5.0),
 "kneel":("large camel kneeling down onto sandy ground, heavy soft thud with a dust puff and a content grunt",2.0),
 "shimmer":("soft magical shimmer, warm airy chime swell, reverent, gentle",3.0),
 "wind":("gentle desert wind breeze, soft and warm, no birds",6.0),
 "scribble":("pen scribbling quickly on old paper map",1.5),
 "door":("old wooden door creaking open, short",1.0),
 "neigh":("a horse neighing once, farm, close",1.5),
 "rise":("cinematic soft whoosh rising upward with airy shimmer",1.8),
 "gong":("soft deep frame drum hit with gentle reverb, title card",1.5),
 "laugh":("two young men laughing together briefly, casual, outdoor",2.0),
 "music":("gentle uplifting Malay nasyid style background instrumental, rebana and kompang frame drums with soft hand claps, warm, steady medium-fast rhythm, no vocals, loopable",22.0),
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
