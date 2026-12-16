# Run with the original game data file. No game graphics are distributed.
import sys, numpy as np, hashlib
from PIL import Image
f=sys.argv[1]
raw=open(f,'rb').read()
print(hashlib.sha256(raw).hexdigest())
a=np.asarray(Image.open(f).convert('RGB'))
for x,y,h in [(167,352,'679c00'),(235,168,'ff6630'),(65,238,'52f100'),(267,326,'9e33ff')]:
 assert bytes(a[y,x]).hex()==h
wall=(a==[64,64,65]).all(2)
assert wall.sum()==20728
# store scanline intervals of collision coordinates, not the game's PNG
with open('walls.txt','w') as f:
 for y,row in enumerate(wall):
  for x0,x1 in np.flatnonzero(np.diff(np.r_[0,row,0])).reshape(-1,2):
   print(y,x0,x1,file=f)
