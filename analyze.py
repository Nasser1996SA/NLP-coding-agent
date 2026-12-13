import json,collections
files=['results/base.json','results/tuned.json','results/agent.json']
a,b,c=[{r['id']:r for r in json.load(open(f))} for f in files]
assert a.keys()==b.keys()==c.keys()
for label,rows in zip(['Base','Tuned','Agent'],[a,b,c]):
    print(label,sum(r['passed'] for r in rows.values()),'/',len(rows))
    errors=collections.Counter()
    for r in rows.values():
        if not r['passed']:
            e=r['history'][-1]['error']; errors[next((x for x in ['SyntaxError','NameError','TypeError','AssertionError','Timeout','ImportError'] if x in e),'Other')]+=1
    print(errors)
for x,y in [(a,b),(b,c)]:
    print('Wrong to right',sum(not x[k]['passed'] and y[k]['passed'] for k in x),'Right to wrong',sum(x[k]['passed'] and not y[k]['passed'] for k in x))
