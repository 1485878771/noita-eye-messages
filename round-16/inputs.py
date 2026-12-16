import json
E=json.load(open('eyes.json'));R=json.load(open('patterns.json'))
# training uses E1 E2 E3 W1 W2, evaluation E4 E5 W3 W4
with open('numeric.txt','w')as f:
 for k in ['east-1','east-2','east-3','west-1','west-2','east-4','east-5','west-3','west-4']:
  r=E[k][1:];print(len(r),*r,file=f)
 for group in R:
  for r in group:print(len(r),*r,file=f)
