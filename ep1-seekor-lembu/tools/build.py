import json
t=open('/root/hf/ep1/timing.json').read(); d=json.loads(t)
s=open('/root/hf/src/index.src.html').read().replace('__TIMING__',t).replace('__TOTAL__',str(d['total']))
open('/root/hf/ep1/index.html','w').write(s)
