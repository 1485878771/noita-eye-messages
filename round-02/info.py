import json
data={k[0].upper()+k[-1]:v for k,v in json.load(open('second.json')).items()}
def tables(row):
 out=[];current={t:t for t in range(83) if t!=66};seen=[]
 out.extend([None,None])
 for t,c in enumerate(row[2:],2):
    a=current.pop(c);current[row[t-1]]=a
    if a in seen:
      out.append((a,True,seen[:seen.index(a)]))
      seen.remove(a)
    else:out.append((a,False,seen[:]))
    seen.insert(0,a)
 return out
