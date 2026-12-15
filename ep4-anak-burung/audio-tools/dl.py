import json,subprocess,os
D='/tmp/claude-tool-results/5a372ab5-1a8a-5c54-b977-e03b0127713d/'
L=[("s02","ameng","iHWHfdd7w1d730NTRWg3","iRstoOVSh7qSgMd5qyW3"),("s03","raja","mN7hJWgi56nBqClweEbe","wjmUxsDZXXBeORMohHJC"),("s04","raja","ucPGPkSlgj3UE4EdXa5T","7GDgbV54qRSwtDk6P93U"),("s05","raja","tffp2v4c89CKEtOrcTLZ","iPMXKM5LMh9aOeOhUZHv"),("s06","raja","7LcOzYgybnXiIKplzGt3","53eOTOJkV8gHMmk9I6gq"),("s07","raja","50GCaPeWjgrHELbPv1B4","JgoAq7euZSZ42aDKQ86T"),("s08","ameng","8XHFBK2RUCrzBJCeeSln","LVVx5830oH342ol9jZGw"),("s09","raja","ti4NvkXlUodp9XAy2xud","p2ytiKKUcT4U06CBHHDL"),("s10","raja","b4RzoP5VgEPdppKBvWJC","7KyilA9IqXl4yyGktTn1"),("s11","raja","vU292xNPvuif7hneykZP","5iSPDIAySkv8pgV9NUpr"),("s12a","raja","uXyLznoTn6q0txPseNIU","KwUfEZCnnbfU6qXlbQsU"),("s12b","ameng","LveF63TDNRTCOEjTxeRY","zdBD60b7q4wwAdbJfrlx"),("s13a","ameng","0UX9YtPbKp4yHQmRHLeu","JAaXvfwejRiKkTyLU48u"),("s13b","raja","BEopWiYZchqDdaQSCZDo","YCW7njNfPDYHiqIFWHxd")]
gens={};media={};links={}
for f in ['toolu_01DWFPxpB7FhdmUf4S4xtjGA-af18f94b.txt','toolu_01UUB4TFMRHvCYmoXipaS9qc-f16e540d.txt']:
  d=json.load(open(D+f))
  for g in d['generations']: gens[g['id']]=g
  for m in d['media']: media[m['generation_id']]=m
  for l in d['generation_links']: links[l['generation_id']]=l['fallback_download_url']
def sess(g): return g['content_url'].split('content_generation/')[1].split('/')[0]
out=[]
for sc,who,*ss in L:
  for t,s in enumerate(ss,1):
    g=[x for x in gens.values() if sess(x)==s]
    assert len(g)==1,(sc,s,len(g)); g=g[0]
    fn=f"ep4_{sc}_{who}_t{t}.mp3"
    if not os.path.exists(fn):
      r=subprocess.run(['curl','-sfL','-o',fn,links[g['id']]])
      if r.returncode: subprocess.run(['curl','-sfL','-o',fn,media[g['id']]['url']],check=True)
    m=media.get(g['id'],{})
    out.append(dict(scene=sc,who=who,take=t,file=fn,text=g['prompt'],dur=g['duration_secs'],words=m.get('words') or m.get('alignment')))
json.dump(out,open('lines.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['file'],o['dur'],bool(o['words']))
