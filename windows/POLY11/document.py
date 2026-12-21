from pathlib import Path
import csv,json
def tab(file):
 with open(file,encoding='utf-8-sig') as f:return list(csv.reader(f))[1:]
summary={r[0]:list(map(float,r[1:])) for r in tab('summary.csv')}
changes={r[0]:list(map(float,r[1:])) for r in tab('field_changes.csv')}
zones=tab('zones.csv')
data=[json.loads(Path(x+'/result.json').read_text()) for x in ['A','B']]
checks=json.loads(Path('checks.json').read_text())
lines=[]
for k,name,n in [('X','出口转化率 (%)',5),('Mn','Mn (g/mol)',1),('Mw','Mw (g/mol)',1),('D','Đ',5),('Tout','出口温度 (℃)',4),('Tmax','最高温度 (℃)',4),('dp','压降 (Pa)',3),('muOut','出口黏度 (Pa·s)',6),('muMean','体积平均黏度 (Pa·s)',5),('muMax','最高黏度 (Pa·s)',4),('Qrxn','聚合放热 (W)',5),('Qbath','外壁净散热 (W)',5)]:
 b,a,c,da,dc,total=summary[k]
 lines.append(f'|{name}|{b:.{n}f}|{a:.{n}f}|{c:.{n}f}|{dc:+.{n}f}|{total:+.{n}f}|')
m=changes['both'];w=changes['distribution']
s=f"""## 主要结果

转化率差值以百分点表示。B−A 衡量在已反馈 Mw 的条件下，加入 Đ 引起的额外变化，包含流动和热反馈。

|指标|POLY07-A|A 仅 Mw|B 同时 Mw、Đ|B−A|B−基准|
|---|---:|---:|---:|---:|---:|
"""+'\n'.join(lines)+f"""

B 相对基准的三维速度矢量场体积加权 L² 相对差为 {m[0]:.4f}%，黏度场为 {m[1]:.3f}%。B 相对 A 的对应差异分别为 {w[0]:.4f}% 和 {w[1]:.3f}%。这里的相对差按体积加权的差值范数除以参考场范数计算。

![纵向中截面](section.png)

## 局部变化

按 POLY07-A 局部转化率固定分区，便于比较相同位置。黏度变化为逐单元相对变化的体积加权平均值，分区不代表轴向位置。

|基准局部转化率|体积占比|B 相对基准的黏度变化|B 相对 A 的黏度变化|
|---|---:|---:|---:|
"""
for r in zones:
 l,h,v,mw,di,b,a,dc,dw=map(float,r)
 s+=f'|{l*100:.0f}–{h*100:.0f}%|{v:.4f}%|{dc:+.3f}%|{dw:+.3f}%|\n'
s+="""
最高黏度下降与压降上升可以同时发生。大部分网格体积中聚合物的 Mw 高于参考值，黏度增量得到放大。高转化率区的 Mw 较低且分布较宽，黏度增量受到抑制，这些区域所占体积很小。流阻还与各位置的速度梯度有关，不能仅用黏度峰值判断。

## 验证

"""
for key,case in zip(['A','B'],data):
 c=checks[key]
 s+=f"- {key} 组求解耗时 {case['sec']:.0f} 秒。最后 50 步转化率变化 {c['dX50pp']:.3g} 个百分点，峰温变化 {c['dT50']:.3g} ℃，Mw 变化 {c['dMw50']:.3g} g/mol。总能量相对残差 {c['energy']:.3g}，流量相对残差 {c['flow']:.3g}，单体源项积分与出口转化率之差 {c['monomer']:.3g}，重复单元近似收支偏差 {100*c['chain_units']:.4f}%。\n"
s+="""
由末态重算黏度，并抽取每组 4096 个单元，用 48 点 Gauss–Hermite 积分复核对数正态分布的分数阶矩。见 checks.json。数值收敛不能消除流变模型的不确定性。未对本次微小的出口差异单独开展网格收敛检验。

## 数据与重算

- A、B 各含 fields.npz（流场、温度、组分及矩）、rheology.npz（局部 Mn、Mw、D、动力黏度 mu、修正因子）、solid.npz、interface.npz、history.csv、moments.csv 和 result.json。空间单位 m，温度 ℃，动力黏度 Pa·s。solid.npz 与 interface.npz 的 mm 数组以毫米表示。
- 在 WSL 空目录中解压 replay.tar.gz，运行 bash runBoth.sh。需要 OpenFOAM 2606、MPI、系统 Python 3 与 NumPy。初始时刻目录 450 对应累计迭代 800，末态目录 700 对应累计迭代 1050，均非物理秒。两组使用相同初场，按顺序运行。
- compare.py 在 WSL 的 Polymer-ReactorLab/POLY11 内运行，使用相邻 POLY07A、RTD01 及系统 Python 的 VTK 和 Matplotlib。checks.py 可在结果目录独立运行。
"""
Path('README.md').write_text(Path('model.md').read_text(encoding='utf-8-sig').split('## 工况')[0]+s+'\n## 工况'+Path('model.md').read_text(encoding='utf-8-sig').split('## 工况')[1],encoding='utf8')
