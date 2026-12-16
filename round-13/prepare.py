import json
data=json.load(open('eyes.json'))
check=json.load(open('check.json'))
assert data['eyes']==['center','up','right','down','left']
total=0
with open('seq.txt','w') as out:
 for k,s in data['messages'].items():
  rows=s.strip('5').split('5')
  tri=''
  for a,b in zip(rows[::2],rows[1::2]):
   for i in range(0,len(a),3):
    tri+=a[i:i+2]+b[i]+b[i+1:i+3][::-1]+a[i+2:i+3]
  ns=[int(tri[i:i+3],5) for i in range(0,len(tri),3)]
  ref=check[k[:-1]+'-'+k[-1]]
  print(k,len(tri),[len(r) for r in rows],[(i,x,y) for i,(x,y) in enumerate(zip(ns,ref)) if x!=y][:10])
  assert ns==ref and len(tri)==sum(map(len,rows))==3*len(ns)
  total+=len(tri)
  print(k[0].upper()+k[-1], ' '.join(rows),file=out)
assert total==3108
