from pathlib import Path
s=Path('../POLY07A/plot.py').read_text(encoding='utf8')
s=s.replace('POLY05/','POLY07A/').replace('POLY05 流体','基准流体').replace('A 组','凝胶模型').replace('vmax=130','vmax=95').replace('45,60,80,100,130','45,60,75,90').replace('POLY07-A   恒温外壁下的固液共轭传热','POLY10-D   凝胶效应与固液共轭传热')
s=s[:s.index('fig.text(.045,.858')]+"""fig.text(.045,.858,'流体与 PP 的纵向中截面   /   入口 45 ℃   ·   PP 外表面 60 ℃   ·   流量 12.21 mL/min',size=13,color='#496679')
"""+s[s.index('r=vtk.vtkOpenFOAMReader'):]
Path('plot.py').write_text(s,encoding='utf8')
