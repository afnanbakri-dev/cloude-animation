import json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
t=open('timing.json').read(); d=json.loads(t)
s=open('tools/index.src.html').read().replace('__TIMING__',t).replace('__TOTAL__',str(d['total']))
open('index.html','w').write(s); print('index.html built,',d['total'],'s', '(ANGGARAN, tiada audio)' if d.get('estimate') else '')
