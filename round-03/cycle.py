from info import data
T=[set() for _ in range(83)]
for row in data.values():
 for i,c in enumerate(row[1:]):T[c].add(i)
def signatures(m):
 return [sum(1<<x for x in {i%m for i in a}) for a in T]
if __name__=='__main__':
 for m in range(1,84):
  sizes=sorted(a.bit_count() for a in signatures(m))
  b=m*30//83
  print(m,b,sizes[m-1],sum(x<=b for x in sizes),sum(x==b for x in sizes),sum(x+2<=b for x in sizes))
