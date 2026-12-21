import json, math, sys
from pathlib import Path
import manifold3d as md
import numpy as np
M=md.Manifold
g=json.loads(Path('geometry.json').read_text())
R=g['tubeID']/2; p=g['pitch']; w=R/3; cap=g['strip']; N=g['facets']; count=g['count']
def cyl(r,h,z=0,r1=-1):return M.cylinder(h,r,r1,N).translate((0,0,z))
def box(a,b,c):return M.cube((a,b,c),True)
def union(seq):return M.batch_boolean(seq,md.OpType.Add)
def insert(k,extra=0):
 h=p*k;pieces=[]
 for j in range(6):
  y=(j-2.5)*w
  angle=45*(-1)**j
  for m in range(-4,5):
   x=m*p
   pieces.append(box(60,w+.001,g['plate']).rotate((0,angle,0)).translate((x+(-1)**j*h/2,y,h/2)))
 for z0,offset in [(-cap/2, 0),(h+cap/2,0)]:
  for m in range(-2,3):
   pieces.append(box(g['stripWidth'],27,cap+.002).translate((m*p+offset,0,z0)))
 plates=union(pieces[:54]) ^ box(35,35,h).translate((0,0,h/2))
 return ((plates+union(pieces[54:])) ^ cyl(R+extra,h+2*cap,-cap)).translate((0,0,cap))
def turn(r,radius):
 return md.CrossSection.circle(r,N).translate((radius,0)).revolve(128,90).rotate((90,0,0))
B=g['bendRadius'];L=g['bridge'];A=B+L/2;rp=g['portID']/2
def crown(t=0):
 right=turn(R+t,B).translate((L/2,0,0))
 mid=cyl(R+t,L+.02,-L/2-.01).rotate((0,90,0)).translate((0,0,B))
 vent=cyl(g['ventID']/2+t,R+g['ventHeight']+t,B)
 return union([right,right.mirror((1,0,0)),mid,vent])
def base(t=0):
 r=rp+t;H=g['barrel'];C=g['cone'];E=g['portBend'];S=g['portStraight'];D=g['portArm']
 z=-H-C-S
 # 90 degree bend ending in a transverse arm and second downward elbow
 q=turn(r,E).mirror((0,0,1)).translate((-E,0,z))
 q2=turn(r,E).mirror((1,0,0)).translate((-E-D,0,z-2*E))
 arm=cyl(r,D+.02,-D-E-.01).rotate((0,90,0)).translate((0,0,z-E))
 end=cyl(r,7,z-2*E-7).translate((-D-2*E,0,0))
 return union([cyl(R+t,H,-H),cyl(r,C,-H-C,R+t),cyl(r,S+.01,z-.01),q,q2,arm,end]).rotate((0,0,90))
def fins():
 return union([box(2*R+1,g['finWidth'],g['finDepth']).translate((0,y,-g['finDepth']/2)).rotate((0,0,90)) for y in [-p,0,p]])
def inspect(a):return [str(a.status()),round(a.volume()/1000,6),len(a.decompose())]
if __name__=='__main__':
 for obj in [insert(1),insert(2),base(),base()-fins(),crown()]:print(inspect(obj))
