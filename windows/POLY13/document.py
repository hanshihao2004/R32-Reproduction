from pathlib import Path
import csv,json,math
import numpy as np
def read(k):return json.loads(Path(k+'.json').read_text())
a,b,base=read('A/result'),read('B/result'),read('baseline')
extra=list(csv.DictReader(open('kin.csv')))
assert len(extra)==4
rows=[]
for k,title,n,ref in [('X','出口转化率 (%)',3,'49.96'),('Mn','Mn (g/mol)',0,'约 93,000'),('Mw','Mw (g/mol)',0,'约 216,000'),('D','Đ',4,'约 2.34'),('Tout','出口温度 (℃)',4,'未报告'),('Tmax','流体峰温 (℃)',4,'未报告'),('ppMax','PP 峰温 (℃)',4,'未报告'),('Qrxn','聚合热源 (W)',3,'0'),('Qbath','PP 向水浴的净热流 (W)',3,'未报告'),('Iused','引发剂消耗率 (%)',3,'未报告'),('muOut','出口黏度 (Pa·s)',4,'未报告'),('dp','压降 (Pa)',2,'未报告')]:
 rows.append(f"|{title}|{base[k]:,.{n}f}|{a[k]:,.{n}f}|{b[k]:,.{n}f}|{ref}|")
s=f"""# POLY13  R32 实验 5 的稳态复现对照

**恢复论文中的无放热能量方程后，出口侧高温区消失，但未能复现论文报告的转化率和分子量。** A 为按印刷公式求解的主算例，B 为 PP 导热系数敏感性对照。两组均未调参拟合论文结果。

## 出口与传热

|指标|POLY07-A|POLY13-A|POLY13-B|R32 模拟|
|---|---:|---:|---:|---:|
"""+"\n".join(rows)+f"""

- A 相对论文，转化率低 {49.96-a['X']:.2f} 个百分点，Mn、Mw 分别低约 {100*(1-a['Mn']/93000):.1f}% 和 {100*(1-a['Mw']/216000):.1f}%。A 相对 POLY07-A 的转化率变化为 {a['X']-base['X']:.2f} 个百分点。两者同时改变了动力学、物性、重力处理和热源，不能用这个差值单独估计聚合热效应。
- B 相对 A 的转化率变化为 {b['X']-a['X']:+.2f} 个百分点。对照中的 PP 导热系数差别很大，但单靠这一改动没有弥合论文差距。
- A 和 B 的流体体积平均温度分别是 {a['Tmean']:.3f} ℃ 和 {b['Tmean']:.3f} ℃。A 体积约 121.843 mL，名义停留时间约 598.74 s。顶部排气支管附近有约 0.028 mL 流体的局部转化率超过 90%，其局部最大值不能代表出口结果。更多分区数据见 regions.csv。

![反应器温度和转化率](section.png)

## 为什么不能仅从温度解释差距

A 的温度场和流场固定后，重新求解 17 个输运变量。下表为独立参数替换，未重新求解压降、黏度或传热。单位为 g/mol。

|固定场动力学|转化率 (%)|Mn|Mw|Đ|迭代次数|单体源积分误差|
|---|---:|---:|---:|---:|---:|---:|
"""
for r,label in zip(extra,['表 1 原值','仅换三级增长','仅换回咬','两项均换为 POLY07-A 取值']):
 s+=f"|{label}|{float(r['Xpct']):.4f}|{float(r['Mn']):,.0f}|{float(r['Mw']):,.0f}|{float(r['D']):.4f}|{r['iter']}|{float(r['sourceError']):.2g}|\n"
s+="""
60 ℃ 下，表 1 的三级自由基增长系数为 0.004959 m³/(mol·s)，POLY07-A 为 0.037842 m³/(mol·s)，相差约 7.63 倍。按现有反应网络，该参数也联动三级自由基对溶剂和 IPA 的链转移项。只换三级增长后，分子量明显接近图 9，但转化率仍未接近图 8。结果不能证明作者的实际 COMSOL 工程使用了不同参数。优先核对作者工程中的增长单位、回咬、引发剂动力学以及出口矩的平均方式。

另用表 1 参数做 600 s、60 ℃ 的理想平推流检查。隐式时间步从 0.1 s 减到 0.01 s 后，转化率从 10.90989% 变为 10.90982%。该检查沿用相同动力学实现，只用于判断几何和温度的影响，不能独立验证反应网络。

## 数值检查

"""
for label,v in [('A',a),('B',b)]:
 m=np.loadtxt(label+'/moments.csv',delimiter=',',skiprows=1)
 h=np.loadtxt(label+'/history.csv',delimiter=',',skiprows=1)
 s+=f"""### {label} 组

8 进程，{v['iterations']} 步，求解器耗时 {v['sec']:.0f} s。最后 50 步出口转化率变化 {100*v['deltaX50']:.3g} 个百分点，出口温度变化 {h[-1,2]-h[-51,2]:.3g} ℃，Mn 和 Mw 变化 {m[-1,2]-m[-2,2]:.3g} 和 {m[-1,3]-m[-2,3]:.3g} g/mol。流量相对误差 {v['qerr']:.3g}，单体源积分与出口转化率差 {v['Xerr']:.3g}，整体能量相对残差 {v['Etotal']:.3g}，以单体和链长一阶矩计的重复单元收支偏差 {100*v['massChainError']:.4g}%。后者包括链转移再引发时的链长记账近似。

|物性|最小值|最大值|
|---|---:|---:|
"""
 for k,t in [('rhoRange','流体密度 kg/m³'),('cpRange','流体比热 J/(kg·K)'),('kRange','流体导热 W/(m·K)'),('kPP','PP 导热 W/(m·K)')]:
  lo,hi=v[k];s+=f'|{t}|{lo:.6g}|{hi:.6g}|\n'
 s+='\n'
s+=Path('method.md').read_text(encoding='utf-8-sig')
s+="""

## 数据与复算

在 WSL 的空目录中解压 replay.tar.gz 后运行 bash runBoth.sh。需要 OpenFOAM 2606、8 个 MPI 进程及系统 Python 3 和 NumPy。A 从 POLY07-A 的目录 450 接续，先把温度初场限制在 60 ℃ 以内，前 60 步渐入重力项。B 从 A 的流体末态接续，固体由 60 ℃ 初始化。两个求解过程均为稳态，目录编号加 350 为累计迭代序号，目录编号不是秒。两组的 fields.npz、thermal.npz、solid.npz、interface.npz 分别保存流体、物性、固体、界面结果。压强为扣除参考静水压后的值。

使用 g++ -O3 -std=c++17 plug.cpp -o plug 和 ./plug 可重算平推流检查。固定场诊断用 g++ -O3 -std=c++17 -fopenmp kin.cpp -o kin 和 ./kin，使用包中根据本次 A 末态预生成的 input.bin。绘图脚本 compare.py 使用项目中的同级 POLY07A、RTD01 及 VTK、Matplotlib。
"""
Path('README.md').write_text(s,encoding='utf8')
