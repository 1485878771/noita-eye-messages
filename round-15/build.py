from model import *
from flask import pool
from pathlib import Path
p=Path('page.tpl').read_text()
for k,v in dict(mask=mask,names=materials,pool=pool,examples=[coords(eyes(s))for s in (123,2,1249563923)]).items():p=p.replace('%%'+k+'%%',json.dumps(v,separators=(',',':')))
Path('Eye-Alchemy.html').write_text(p.replace('%%engine%%',Path('engine.js').read_text()))
