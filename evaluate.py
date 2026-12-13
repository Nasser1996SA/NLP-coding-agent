import argparse,json
from model import load
from runner import agent
p=argparse.ArgumentParser(); p.add_argument('--adapter'); p.add_argument('--output',required=True); p.add_argument('--retries',type=int,default=0); p.add_argument('--data',default='data/golden.json'); a=p.parse_args()
rows=json.load(open(a.data)); pair=load(a.adapter); results=[]
for r in rows:
    h=agent(pair,r['task'],r['name'],r['tests'],a.retries)
    results.append(dict(id=r['id'],passed=h[-1]['passed'],history=h)); print(r['id'],h[-1]['passed'],flush=True)
    with open(a.output,'w') as f: json.dump(results,f,indent=2)
print('Task success:',sum(r['passed'] for r in results)/len(results))
