from pathlib import Path
import re
def lines(p):return Path(p).read_text().splitlines()
a=lines('robustness.txt')
b=lines('drop2.txt')
c=lines('exception.txt')
d=[list(map(int,x.split())) for x in lines('header.txt')]
assert len(a)==10 and all('excluded 83' in x for x in a)
assert len(b)==36
rest=[(r.split(' missing')[0],int(re.search(r'inconclusive \[(\d+)\]',r)[1]))for r in b if 'excluded 83' not in r]
assert rest==[("('E5', 'W2')",7),("('E5', 'W4')",1),("('W2', 'W4')",3)]
for key,m in rest:
 assert f'{key} exception {m} eligible {m}' in c
 assert any(x.startswith('DP '+key+' (31,')for x in c)
assert all(len(x)==3 and x[2]==0 for x in d) and [x[0]for x in d]==list(range(1,84))
print('PASS: 9 single deletions, 36 double deletions and',sum(x[0]for x in d),'header slope checks')
