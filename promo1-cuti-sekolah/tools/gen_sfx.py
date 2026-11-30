# Jana SFX + muzik latar dengan ElevenLabs (env ELEVENLABS_API_KEY). Fail sedia ada dilangkau.
import json, urllib.request, os, time
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
K=os.environ["ELEVENLABS_API_KEY"]
SFX={
 "ring":("modern smartphone ringtone, cheerful marimba melody, rings twice, clean",2.5),
 "kids":("two small kids giggling and bouncing on a sofa, playful squeals, indoor",3.0),
 "camel":("a camel grunting and groaning, close up, funny",1.6),
 "goat":("a baby goat bleating twice, farm",1.2),
 "peacock":("a peacock calling loudly once",1.2),
 "pop":("cartoon bubble pop, short and bright, UI",0.5),
 "water":("gentle lake water lapping against a small paddle boat, pedals splashing softly",5.0),
 "kaching":("cash register ka-ching, coins, bright and short",1.0),
 "drop":("cartoon wooden block drop, soft thud with small bounce",0.5),
 "reel":("fishing reel spinning fast then a fish splashes out of the water",1.8),
 "spot":("heavy spotlight switching on, mechanical clunk, hall reverb",0.6),
 "cafe":("cozy outdoor cafe ambience, plates and cutlery clinking, soft chatter",5.0),
 "car":("small car engine starting and driving away slowly on a gravel road",3.5),
 "birds":("countryside daytime ambience, birds chirping, light breeze, no people",12.0),
 "music":("upbeat cheerful family-friendly background music, ukulele, light claps and glockenspiel, happy holiday vibe, instrumental, loopable",22.0),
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
