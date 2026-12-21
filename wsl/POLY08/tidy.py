from pathlib import Path
s=Path('prep.py').read_text()
s=s.replace("exec(s)","""s=s[:s.index('st=dict(')]+'assert abs(q/2.035e-7-1)<1e-6\\n'+s[s.index('# Use continuity'):]
exec(s)""")
Path('prepare_from_project.py').write_text(s)

