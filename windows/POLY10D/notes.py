import json,csv
from pathlib import Path
p=Path(__file__).resolve().parent
a,b=[json.loads((p/(k+'.json')).read_text()) for k in ('result','baseline')]
chains=list(csv.DictReader((p/'chains.csv').open()))
rows=[]
for label,key,n in [('出口转化率 (%)','X',3),('Mn (g/mol)','Mn',0),('Mw (g/mol)','Mw',0),('分散系数','D',4),('出口温度 (℃)','Tout',3),('流体最高温度 (℃)','Tmax',3),('固体最高温度 (℃)','ppMax',3),('聚合放热 (W)','Qrxn',4),('外表面净散热 (W)','Qbath',4),('SMX 净吸热 (W)','QsmxNet',4),('出口黏度 (Pa·s)','muOut',4),('压降 (Pa)','dp',2),('引发剂消耗率 (%)','Iused',2)]:
 rows.append(f"|{label}|{b[key]:.{n}f}|{a[key]:.{n}f}|{a[key]-b[key]:+.{n}f}|")
s=f"""# POLY10-D 三维稳态聚合及凝胶效应

以 POLY07-A 的收敛解为初值，继续迭代 {a['iterations']} 次。8 进程求解耗时 {a['sec']:.0f} 秒。出口量按体积流量加权，Mn、Mw 以出口死链矩通量之比计算。百分数列的差值为百分点。

|指标|POLY07-A|POLY10-D|差值|
|---|---:|---:|---:|
"""+'\n'.join(rows)+f"""

本次转化率比项目记录的 R32 参考值 49.96% 高 {a['X']-49.96:.2f} 个百分点。Mn、Mw 均比原基准低，当前凝胶效应假设不能解释分子量偏低问题。数值收敛无法验证动力学假设。

![截面](comparison.png)

## 条件与方程

455603 个流体单元，2425241 个 PP 体素。进料 45 ℃，12.21 mL/min。nBA、EA、IPA、V65 质量分数依次为 40%、49.8%、10%、0.2%。SMX 与外壳采用相连的 PP 导热域，导热系数 0.22 W/(m·K)，外表面 60 ℃，没有另设水浴侧换热系数。反应热 604 kJ/kg BA。保留基准的 17 个化学变量、链转移、回咬、β 断裂、零至二阶矩和终止比例。

每轮联立更新速度、压力、浓度、反应热、流体与固体温度及黏度。令 X 为局部单体转化率，m 为式 S2 的加权黏度数值，单位 Pa·s。沿用基准近似，将 EA 和微量引发剂合并为 0.50 的物性权重，IPA 取 0.10，BA 取 0.40(1−X)，PBA 取 0.40X。

- 动量方程沿用 R32 式（49），μ = 0.00027 + 0.72 exp(1.92m)。
- 动力学采用 g(m) = 0.00027 + 0.71574 exp(1.9192m)，r = g(m(T,X))/g(m(T,0))。
- 对 ss、st、tt 三通道，α = 1250 kp / kt₀，F = [1/r + α(1−X)]/(1+α)，kt = kt₀(T) F。kp 依次取二级增长系数、两类增长系数的算术平均、三级增长系数。kt₀ 沿用 POLY07-A 的 Arrhenius 参数。所有自由基及矩方程同步使用更新的 kt。
- 相对黏度定义、X 的选取、交叉增长系数及归一化均为本次建模假设。归一化使 F(0)=1。[Klages 等](https://doi.org/10.1002/marc.202100620) 的补充材料没有规定这套组合，图 S2 的拟合样品不含 IPA。没有独立标定链段扩散系数。结果仅代表这一模型下的稳态解。

## 死链零阶矩源项

下表为全流体域体积积分，单位 nmol/s。通道贡献按生成死链的条数统计，含歧化权重，不等同于终止事件份额。各项同时受温度、浓度和流动影响。

|通道|基准|本次|增量|
|---|---:|---:|---:|
"""+'\n'.join(f"|{r['dead_chain_source']}|{float(r['base_nmol_s']):.3f}|{float(r['gel_nmol_s']):.3f}|{float(r['delta_nmol_s']):+.3f}|" for r in chains)+f"""

## 可靠性检查

最后 50 步出口转化率变化 {100*a['deltaX50']:.3g} 个百分点，峰温变化 {a['deltaT50']:.3g} ℃。总能量相对残差 {a['Etotal']:.3g}，流量相对误差 {a['qerr']:.3g}，单体源项积分与出口转化率差 {a['Xerr']:.3g}。见 moments.csv、result.json 和 history.csv。OpenFOAM 保存目录编号比累计迭代编号小 350，均不代表物理秒。

![收敛曲线](convergence.png)

## 重算

在 WSL 的空目录解压 replay.tar.gz，使用 OpenFOAM 2606 和 8 个 MPI 进程运行 bash replay.sh，随后运行 python3 -s verify.py（依赖 NumPy）。重算包已包含基准初场、PP 初始温度、网格、界面索引和源码。输出 fields.npz、solid.npz、interface.npz 和 gel.npz 分别记录流体、固体、界面及局部凝胶修正。gel.npz 的 factors 和 kt 依次按 ss、st、tt 排列，kt 单位 m³/(mol·s)。额外的绘图及基准比较脚本沿用 WSL 项目中的相邻 POLY07A 和 RTD01 目录。
"""
(p/'README.md').write_text(s,encoding='utf8')
