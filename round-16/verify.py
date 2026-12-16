import json,sys
e=json.load(open('eyes.json'))
d=json.load(open(sys.argv[1]))
assert d['eyes']==['center','up','right','down','left']
total=0
for k,s in d['messages'].items():
 rows=s.strip('5').split('5');tri=''
 for a,b in zip(rows[::2],rows[1::2]):
  for i in range(0,len(a),3):
   tri+=a[i:i+2]+b[i]+b[i+1:i+3][::-1]+a[i+2:i+3]
 ns=[int(tri[i:i+3],5) for i in range(0,len(tri),3)]
 assert ns==e[k[:-1]+'-'+k[-1]] and len(tri)==sum(map(len,rows))==3*len(ns)
 total+=len(tri)
assert total==3108
print('1036/1036 identical')
