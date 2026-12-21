exec(open('work/r32update.py',encoding='utf-8-sig').read().split("backup=base")[0])
import csv
backup=base/'before_POLY04'
backup.mkdir(exist_ok=True)
for ext in ['docx','pdf']:
 file=base/('R32_summary.'+ext)
 if not (backup/file.name).exists():shutil.copy2(file,backup/file.name)
d=Document(backup/'R32_summary.docx')
d.paragraphs[1].runs[0].text+='平推流筛查显示，停留时间和二级自由基增长对转化率影响最大。60 ℃ 附近，温度每升高 1 ℃，POLY03 转化率约增加 1.78 个百分点。'
def rows(name):
 with (base/'POLY04_screen'/(name+'.csv')).open() as f:return list(csv.DictReader(f))
title('09   POLY04 转化率敏感度分析')
para('沿用实验 5 配方和 17 变量动力学，在理想平推流下逐项改变 14 个参数。基准温度为 60 ℃，停留时间为 600 s。POLY02 和 POLY03 的基准转化率分别为 10.67% 和 29.00%，对应的三维结果为 10.57% 和 28.58%。')
h('单项参数变化对出口转化率的影响')
names=dict(zip('kd p pt a at b g l ss st tt f I tau'.split(),'V65 分解|二级自由基增长|三级自由基增长|二级自由基向单体转移|三级自由基向单体转移|回咬|β 断裂|向聚合物转移|二级自由基间终止|二级与三级自由基交叉终止|三级自由基间终止|引发效率|入口引发剂浓度|停留时间'.split('|')))
data={(r['model'],r['parameter']):r for r in rows('screen')}
def sens(m,i):return float(data[m,i]['elasticity'])
lines=['参数|降低 10% 后|提高 10% 后|S（POLY03）|S（POLY02）']
for i in sorted(names,key=lambda i:-abs(sens('POLY03',i))):
 r=data['POLY03',i]
 lines.append(f"{names[i]}|{float(r['Xminus10_pct']):.2f}%|{float(r['Xplus10_pct']):.2f}%|{sens('POLY03',i):.4f}|{sens('POLY02',i):.4f}")
table('/'.join(lines),[2.23,1.03,1.03,1.1,1.11])
para('两列转化率均为 POLY03 结果。相对敏感度 S 为提高和降低参数后的转化率之差除以基准转化率的 20%。正值表示参数增大会提高转化率。增长系数变化时，相应的溶剂和 IPA 转移速率同步变化。',True)
h('敏感度与实际偏差')
para('停留时间和二级自由基增长对两套模型的影响都最大。POLY03 中，任一项提高 10%，转化率约增加 2.20 个百分点。三级增长与回咬的作用方向相反，且在 POLY02 中更强。β 断裂对转化率影响很小，其对分子量的影响需另行评估。')
title('10   POLY04 反应温度与转化率')
para('在 60 ℃ 附近，POLY03 从 59 ℃ 到 61 ℃ 的转化率提高了 3.55 个百分点，约为 POLY02 同一温区增幅的 2.2 倍。')
h('两套动力学参数下的等温对照')
z,y=[{r['scenario']:float(r['X_pct']) for r in rows(m)} for m in ['POLY02','POLY03']]
table('/'.join(['全域温度|POLY02 转化率|POLY03 转化率|差值（百分点）']+[f'{t[:-1]} ℃|{z[t]:.2f}%|{y[t]:.2f}%|{y[t]-z[t]:+.2f}' for t in y if t.endswith('C')]),[1.3,1.7,1.7,1.8])
para('每行代表一个独立的 600 s 理想平推流算例。入口浓度保持不变，所有 Arrhenius 速率按温度更新。差值为 POLY03 减 POLY02，按未舍入数据计算。',True)
h('哪些差异可以解释转化率偏差')
para('R32 采用 45 ℃ 入口和 60 ℃ 水浴。此前三维模型将全域固定在 60 ℃，未计算入口升温、聚合放热及壁面散热。70 ℃ 等温结果为 49.00%，虽接近论文模拟的 49.96%，但这不能证明反应器内达到或维持了 70 ℃。')
para('核查实验 5 的进料和补充材料式（22）后，确认引发效率 f = 0.5，故 2f = 1。V65 质量分数为 0.2%。二级增长系数在 60 ℃ 为 34.51 m³ mol⁻¹ s⁻¹，与参考文献 36 的参数换算一致。')
table('POLY03 单项对照|转化率|相对基准变化（百分点）/停留时间改为 598.735 s|28.96%|−0.05/改用 Wako 的 V65 分解参数|29.11%|+0.11',[3.05,1.05,2.4])
p=para('核查来源    ',True);link(p,'Asua 等（2004），参考文献 36','https://doi.org/10.1002/macp.200400355');font(p.add_run('      '),10);link(p,'Wako 的 V65 产品数据','https://labchem-wako.fujifilm.com/us/product/detail/WAKUW01LB-V65.html')
para('这两项实际差异都很小。下一步应按论文的热边界条件求解能量方程，比较两套动力学下的温度分布与出口转化率，并继续核实文献 35 的三级增长参数。')
d.save(base/'R32_summary.docx')
