"""Optional certificate regeneration. Python + NumPy/SciPy."""
from check import *
from scipy.optimize import milp,LinearConstraint,Bounds
import numpy as np
from scipy.sparse import csc_matrix
p=neighbors([r[::-1] for r in rows])
c=list(compatible(p))[1:]
A=np.zeros((83,len(c)))
for j,s in enumerate(c):A[list(s),j]=1
result=milp(np.ones(len(c)),integrality=1,constraints=LinearConstraint(csc_matrix(A),1,1),bounds=Bounds(0,1))
solution=[s for s,x in zip(c,result.x) if x>0.5]
assert len(solution)==25
Path('classes.json').write_text(json.dumps(solution))
