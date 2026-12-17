import json,subprocess,os,sys
F=sys.argv[1]
L=[("s01","ameng","yV6SEYGl5Ovo9H28vra4"),("s02a","ameng","tiOl34Y5gAWGpRSmxV94"),("s02b","danish","yBjCRpzrDitWuXrcjy3c"),("s03a","mak","Kyv0oWsjOzWEDJYO2bT8"),("s03b","danish","EvJrKjNN2N3yReoy0BqD"),("s04","ameng","7acxNw8CimV9Vv6LoXmW"),("s05a","raja","45k2V0nbFqVFaLXpqPT2"),("s05b","ameng","lA5MfiLI69qlI09cNQ4D"),("s06","raja","HXpPfWXZnSCgJ7FKsJuD"),("s07","raja","DuQ5EWFHxcul6tFz43Bg"),("s11a","ameng","KGqbQ0CT0uhLv6cCDEQA"),("s11b","raja","QptL83tOMOurRP9pFuyh"),("s12a","danish","Z1bZP0B8jPg1YAiAd6Xd"),("s12b","ameng","FXzz5TQ3rnimhz9nR8Y9"),("s13a","ameng","L1p1wOQy9FzHbZfpBbfS"),("s13b","raja","eo68ils86ene67UTdK3C")]
d=json.load(open(F))
gens={g['id']:g for g in d['generations']}; media={m['generation_id']:m for m in d['media']}
links={l['generation_id']:l['fallback_download_url'] for l in d['generation_links']}
def sess(g): return g['content_url'].split('content_generation/')[1].split('/')[0]
out=[]
for sc,who,s in L:
  g=[x for x in gens.values() if sess(x)==s][0]
  fn=f"ep5_{sc}_{who}.mp3"
  if not os.path.exists(fn): subprocess.run(['curl','-sfL','-o',fn,links[g['id']]],check=True)
  m=media[g['id']]
  out.append(dict(scene=sc,who=who,take=1,file=fn,text=g['prompt'],dur=g['duration_secs'],words=m.get('words') or m.get('alignment')))
json.dump(out,open('lines.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['file'],o['dur'],bool(o['words']))
