from stats import *
for f in ['fluid','empty_fluid']:
 p=stl('models/'+f+'.stl')
 p['tr']*=.001
 with open('models/'+f+'_m.stl','wb') as fh:
  fh.write(bytes(80));fh.write(len(p).to_bytes(4,'little'));fh.write(p.tobytes())
