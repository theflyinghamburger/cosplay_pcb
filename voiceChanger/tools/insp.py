# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
import sys
from build123d import *
c=import_step(sys.argv[1])
def w(n,d=0):
    b=n.bounding_box(); print('  '*d,repr(n.label),type(n).__name__,n.color and tuple(round(x,2) for x in tuple(n.color)),[round(v,2) for v in (b.min.X,b.min.Y,b.min.Z,b.max.X,b.max.Y,b.max.Z)],len(n.solids()))
    if d<2:
        for k in n.children: w(k,d+1)
w(c)
