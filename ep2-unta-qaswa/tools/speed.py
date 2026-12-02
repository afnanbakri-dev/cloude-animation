# Laju tambahan pada semua VO (sekali sahaja setiap fail; ditanda 'sp' dalam align.json)
import json,subprocess,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
F=float(sys.argv[1]) if len(sys.argv)>1 else 1.08
A=json.load(open('tools/align.json'))
for k,v in A.items():
    if v.get('sp'): continue
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"vo/{k}.mp3","-af",f"atempo={F}","-b:a","128k","vo/_t.mp3"],check=True); os.replace("vo/_t.mp3",f"vo/{k}.mp3")
    v['st']=[x/F for x in v['st']]; v['et']=[x/F for x in v['et']]; v['sp']=F
json.dump(A,open('tools/align.json','w')); print('ok')
