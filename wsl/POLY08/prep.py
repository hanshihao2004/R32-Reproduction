from pathlib import Path
s=Path('../POLY02/prep.py').read_text().replace("phi,fi,fo=read(t/'phi')","t=Path('../POLY07A/450');phi,fi,fo=read(t/'phi')").replace('g=D*area/dist','dist[:L]=np.linalg.norm(delta[:L],axis=1);g=D*area/dist')
exec(s)
with open('input.bin','ab') as f:
 (read(t/'theta')[0][order]+318.15).tofile(f)
 np.column_stack([read(t/('Y'+str(k)))[0][order] for k in range(17)]).tofile(f)

