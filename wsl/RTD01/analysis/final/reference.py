"""Digitize only Figure 5a and 6a from the user's local PDF. PDF coordinates in points."""
import pdfplumber,logging,json,sys
logging.disable(50)
with pdfplumber.open(sys.argv[1]) as d:
 for i in [6,7]:
  p=d.pages[i]
  arr=[(a['stroking_color'],a['pts']) for a in p.curves+p.lines if 472<a['x0']<644 and (a['top']>553 if i==6 else a['bottom']<180)]
  json.dump(arr,open('../fig'+str(i-1)+'.json','w'))
