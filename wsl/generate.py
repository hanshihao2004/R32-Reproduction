from build import *
out=Path(sys.argv[1] if len(sys.argv)>1 else 'meshes');out.mkdir()
audit={}
def export(name,a):
 a=a.simplify(.00001)
 print(name,inspect(a),flush=True)
 assert str(a.status())=='No error'
 m=a.to_mesh64();v=np.array(m.vert_properties[:,:3]);f=np.array(m.tri_verts)
 tr=v[f];x,y,z=tr.transpose(1,0,2);n=np.cross(y-x,z-x)
 length=np.linalg.norm(n,axis=1)
 _,ix=np.unique(v,axis=0,return_inverse=True)
 faces=ix[f];edges=np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
 ed,counts=np.unique(np.sort(edges,axis=1),axis=0,return_counts=True)
 audit[name]=dict(volume_mL=a.volume()/1000,components=len(a.decompose()),triangles=len(f),zero_area=int((length==0).sum()),bad_edges=int((counts!=2).sum()),bbox_mm=a.bounding_box())
 print('defects',audit[name]['zero_area'],audit[name]['bad_edges'],flush=True)
 data=np.zeros(len(f),dtype=[('norm','<f4',3),('points','<f4',(3,3)),('attr','<u2')])
 data['norm']=n/np.maximum(length[:,None],1e-25);data['points']=tr
 with open(out/(name+'.stl'),'wb') as fh:
  fh.write(bytes(80));fh.write(len(f).to_bytes(4,'little'));fh.write(data.tobytes())
 with open(out/(name+"64.stl"),"w") as ff:
  ff.write("solid obj\n");ff.writelines(("facet normal %.12g %.12g %.12g\nouter loop\n"+"vertex %.10f %.10f %.10f\n"*3+"endloop\nendfacet\n")%tuple(u) for u in np.c_[data["norm"],tr.reshape(-1,9)]);ff.write("endsolid obj\n")
 return a
for k,key in [(1,'small'),(2,'large')]:export(key,insert(k))
unit=2*p+2*cap;H=count*unit
def legs(obj):return union([obj.translate((x,0,0)) for x in (-A,A)])
def body(height,t=0):
 return legs(base(t)+cyl(R+t,height)) + crown(t).translate((0,0,height))
def stack(e):
 return union([e.rotate((0,0,i%2*90)).translate((0,0,i*unit)) for i in range(count)])
core=body(H)
export('shell',body(H,g['wall'])-core)
inserts=legs(stack(insert(2)))
export('stack',inserts)
con=legs(fins()) ^ core
export('fins',con)
cutters=legs(stack(insert(2,.12))+fins())
flow=export('fluid',core-cutters)
solid=export('reactor',(body(H,g['wall'])-core)+cutters)
export('cutaway',solid-box(140,65,260).translate((0,-32.531,30)))
height=(175.7-2*base().volume()/1000-crown().volume()/1000)*1000/(2*cyl(R,1).volume())
export('empty_fluid',body(height))
export('empty_reactor',body(height,g['wall'])-body(height))
audit['dimensions']=dict(stack=H,empty_length=height,spacing=2*A,top_mL=crown().volume()/1e3,bottom_mL=(base()-fins()).volume()/1e3)
(out/'checks.json').write_text(json.dumps(audit,indent=2))
