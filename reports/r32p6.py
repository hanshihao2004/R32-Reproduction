exec(open('work/r32report.py',encoding='utf-8-sig').read().split("title('R32")[0])
import csv
d=Document(base/'R32_summary.docx')
d.paragraphs[1].runs[0].text='从示踪实验到三维非等温聚合，影响出口转化率最大的变化是聚合热反馈。沿用式（49）时，关闭和开启放热的转化率分别为 21.53% 和 72.04%，论文模拟为 49.96%。第 15～16 节对比四组对照并讨论模型适用范围。'
data={r['case']:{k:float(v) for k,v in r.items() if k!='case' and v} for r in csv.DictReader(open(base/'POLY06/comparison.csv'))}
def val(c,k):return data[c][k]
def diff(i,j,k='X'):return val(i,k)-val(j,k)
keys=['C','A','B','D','05']
lab=['C','A','B','D','POLY05']
cfg=['关|固定','关|式（49）','开|固定','开|式（48）','开|式（49）']
title('15   POLY06 放热与黏度反馈对照')
para('四组对照沿用 POLY05 的 455,603 个流体单元、修正动力学、45 ℃ 入口、60 ℃ 水浴和等效壁面热阻。A、C 仅关闭能量方程中的反应热源。B、C 复用 RTD01 水流场。A、D 更新黏度、速度与压力。')
table('/'.join(['算例|放热|流场|出口转化率|出口 °C|最高 °C|压降 Pa']+[f"{n}|{a}|{r['X']:.2f}%|{r['Tout']:.2f}|{r['Tmax']:.2f}|{r['dp']:.2f}" for n,a,r in zip(lab,cfg,map(data.get,keys))]),[.82,.6,1.04,1.12,.95,.97,1])
para('固定流场的压降只代表水流场。式（48）采用质量加权，式（49）采用原文指数修正。各组均以出口通量加权计算转化率和出口温度。',True)
pic('POLY06/comparison.png',5.55)
para('图 4  各组采用相同色标。上排为温度，下排为转化率。每列对应一组独立的稳态解，不能将迭代过程解释为实际反应器的启动过程。',True)
title('16   POLY06 转化率与分子量对比')
h('逐项改变计算条件')
table('/'.join(['对照方向|变化项|ΔX（百分点）|Δ峰温（℃）|ΔĐ']+[f"{a}|{b}|{diff(i,j):+.2f}|{diff(i,j,'Tmax'):+.2f}|{diff(i,j,'D'):+.3f}" for a,b,i,j in [('A → POLY05','式（49）下放热','05','A'),('C → B','固定流场下放热','B','C'),('C → A','无放热，更新流场','A','C'),('B → POLY05','有放热，更新流场','05','B'),('D → POLY05','式（48）改式（49）','05','D')]]),[1.24,1.85,1.32,1.26,.83])
para('各差值用未舍入数据相减。固定流场与变黏度计算之间同时改变了速度分布和压力求解方式。只有 D 与 POLY05 直接比较两条黏度公式。',True)
h('引发剂消耗与出口死链矩')
table('/'.join(['算例|V65 消耗率|终止贡献|Mn (g mol⁻¹)|Mw (g mol⁻¹)|Đ']+[f"{n}|{r['Iused']:.2f}%|{r['term']:.2f}%|{r['Mn']:,.0f}|{r['Mw']:,.0f}|{r['D']:.3f}" for n,r in zip(lab,map(data.get,keys))]),[.85,1.1,1,1.42,1.43,.7])
para('终止贡献为自由基终止反应生成的死链数占全部死链生成量的比例。Mn、Mw 和 Đ 根据出口通量加权死链矩计算。',True)
h('放热对照的结论与限制')
para(f"在两种流场设定下，开启放热都使转化率提高约 50 个百分点，Đ 从约 2.09 增至约 4。式（49）下，水浴由向流体供热 4.73 W 转为从流体吸热 14.56 W。")
para(f"由式（48）改用式（49）后，压降从 {val('D','dp'):.1f} Pa 变为 697.0 Pa，转化率变化 {diff('05','D'):+.2f} 个百分点。两种黏度公式下都出现高温区，仍需验证背压、相态与固体传热。不能用转化率接近程度选定黏度公式。")
para('R32 模拟转化率为 49.96%。本次对照使用 POLY03 参数和等效壁面热阻，未直接复现论文的全部条件。各组收敛与守恒数据见 POLY06 文件夹中的 comparison.csv。',True)
d.save('work/R32_next.docx')

