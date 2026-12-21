from pathlib import Path
s=Path('analyze.py').read_text()
audit=Path('../POLY06/audit.py').read_text()
read=Path('../POLY02/prep.py').read_text().split("phi,fi,fo=")[0]
audit=audit.replace('exec(Path(\'../POLY02/prep.py\').read_text().split("phi,fi,fo=")[0])',read).replace("root=Path(key) if key!='05' else Path('../POLY05')","root=Path('.')").replace('==int(t.name)','==int(t.name)+350').replace("Path(key+'.json')","(root/'result.json')")
Path('verify.py').write_text(s.split('s=Path')[0]+audit+'\n'+s[s.index('a=np.load(root/'):])

