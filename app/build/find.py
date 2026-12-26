import json,pickle,os
O='/home/claude/app/site/'; parts=pickle.load(open('b2.pkl','rb'))[2]; out=[]
for pi,p in enumerate(parts):
    D=iter(json.load(open(O+f'd/{pi}.json')))
    for u in p['units']:
        if u[4]<0: out.append(0); continue
        d=next(D); bs=[]
        for r,s in d['beats']:
            t=s[0][1]; k=next((x[2] for x in d['shots'] if x[1]>t+.2),0); bs.append([r,' '.join(x[0] for x in s),k])
        out.append([bs,[t[0] for t in d['tiles']]])
json.dump(out,open(O+'find.json','w'),ensure_ascii=False,separators=(',',':')); print(os.path.getsize(O+'find.json'))
