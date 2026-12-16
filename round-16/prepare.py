"""Read acidflow-noita/noitamap src/data/hidden_messages.json (UTF-8).
The included pattern file is enough to run all tests offline."""
import json,re,sys,hashlib
def patterns(s):
 d={}
 return [d.setdefault(c,len(d)) for c in s]
def normal(s):
 s=' '.join(s.upper().split())
 return [re.sub('[^A-Z]','',s),re.sub('[^A-Z]+',' ',s).strip(),s]
if __name__=='__main__':
 b=json.load(open(sys.argv[1]))
 texts={int(i['aliases'][0].split()[-1]):re.sub(r'\s*\[sic\]','',i['text'],flags=re.I) for i in b}
 assert len(texts)==12
 raw=[normal(texts[i]) for i in range(1,13)]
 assert sum(len(v[0])for v in raw)==1946
 if len(sys.argv)>2:
  a=json.load(open(sys.argv[2]))
  assert all(raw[i-1]==normal(a['G'+str(i)]) for i in range(1,13))
 # Group equalities within and between messages, preserving spaces and punctuation as distinct labels.
 with open('patterns.json','w') as fp:
  out=[]
  for mode in range(3):
   vals=[v[mode] for v in raw]
   flat=patterns(''.join(vals))
   u=0;rows=[]
   for v in vals:
    rows.append(flat[u:u+len(v)]);u+=len(v)
   out.append(rows)
  json.dump(out,fp)
