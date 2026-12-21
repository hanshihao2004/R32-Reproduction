exec(open('work/r32report.py',encoding='utf-8-sig').read().split("title('R32")[0])
import csv,json
from docx.enum.section import WD_SECTION,WD_ORIENT
d=Document(base/'R32_summary.docx')
d.sections[0].header.paragraphs[0].runs[0].text='Polymer-ReactorLab     /     R32 反应器复现                                      2026 年 12 月 19 日'
d.paragraphs[1].runs[0].text='复现工作截至 POLY13。按论文公开条件计算，出口转化率为 10.32%，比论文模拟低 39.64 个百分点。第 17～19 节归纳后续验证，第 20 节汇总聚合算例的条件、结果与偏差。'
d.paragraphs[34].text=d.paragraphs[34].text.replace('真实溶液流场及多物理场耦合尚未计算。','后续耦合计算见第 11～19 节。')
d.paragraphs[82].text='水浴侧热阻同时影响前段预热和后段冷却。本节只估算热阻。此后 POLY07-A 及 POLY13 求解固体导热，PP 外表面按原文固定为 60 ℃，未计算有限水浴换热系数。'
def rows(f):
 with open(base/f,encoding='utf-8-sig') as fd:return list(csv.DictReader(fd))
def read(f):return json.loads((base/f).read_text(encoding='utf-8-sig'))
def result(k):return read(k+'/result.json')
ref=[49.96,93000,216000,2.34]
def vals(r):return [float(r.get('Xpct',r.get('X'))),float(r['Mn']),float(r['Mw']),float(r.get('D',r.get('Dispersity')))]
r7=result('POLY07A');r10=result('POLY10D');a=result('POLY13/A');b=result('POLY13/B')
kin=rows('POLY13/kin.csv')
def smallrows(pairs):
 table('/'.join(['算例|X (%)|Mn|Mw|Đ|ΔX']+[f'{name}|{x:.3f}|{m:,.0f}|{n:,.0f}|{dd:.3f}|{x-49.96:+.2f}' for name,(x,m,n,dd) in pairs]),[1.68,.86,1.10,1.11,.8,.95])
def hint():para('X 为出口转化率，ΔX 为相对论文模拟 49.96% 的差值，单位为百分点。Mn、Mw 单位均为 g/mol。各表用未舍入值计算差距。',True)
title('17   POLY07–09  固体导热与链转移')
para('POLY07-A 首次将 PP 外壳与 SMX 内件作为连续导热域。沿用实验 5 配方、45 ℃ 入口、12.21 mL/min、修正动力学和式（49），保留聚合放热。455,603 个流体单元与 2,425,241 个固体体素交换热量，PP 外表面固定为 60 ℃。')
smallrows([('05 等效热阻',vals(rows('POLY06/comparison.csv')[-1])),('07-A 共轭传热',vals(r7)),('08 IPA 常数−10%',vals(next(r for r in rows('POLY08/screen.csv') if r['key']=='ca' and r['factor']=='0.9'))),('09 二级温度项',vals(rows('POLY09/runs.csv')[2]))])
hint()
h('更接近论文的转化率，仍伴随较低的分子量')
para('相比 POLY05，流体峰温从 125.97 ℃ 降至 82.67 ℃。POLY07-A 的放热为 19.71 W，外壁净散热 9.19 W，其中 SMX 从流体净吸热 1.06 W。转化率仅低 2.35 个百分点，但 Mn、Mw 仍比论文图 9 的模拟值低约 25.7% 和 20.3%。论文未计聚合热，两组结果接近不能证明模型一致。')
h('固定温度和流场，单独检验分子量的变化')
para('POLY08 对 17 个参数分别扰动 ±10%。IPA 链转移常数降低 10% 时，Mn 增加约 4,091 g/mol，Mw 增加约 12,667 g/mol，转化率仅下降 0.0013 个百分点。该常数无量纲，变化没有改变 IPA 投料。')
para('POLY09 将 80 ℃ 时的链转移常数固定为 0.00141，考察温度斜率。仅调整二级自由基后，Mw 接近论文，Mn 仍低约 18%，Đ 升到 2.82。温度斜率缺少同配方实验标定，未将候选值用于后续原文复算。')
para('数据索引    POLY07A/result.json、POLY08/screen.csv、POLY08/audit、POLY09/runs.csv。下文省略算例编号的 POLY 前缀。',True)
title('18   POLY10–12  黏度反馈与局部高温')
h('凝胶效应提高转化率，同时增加死链数量')
para('POLY10-D 在 07-A 上加入扩散控制终止。用同温度的拟合黏度比修正三种终止反应，使零转化率时恢复基准值。交叉终止的增长系数取两类自由基的算术平均。上述处理是灵敏度假设，未得到原文确认。')
para('峰温升至 93.09 ℃，引发剂消耗率从 15.10% 升至 28.63%。全域死链生成速率从 472.48 增至 810.41 nmol/s，增幅 71.5%，超过单体转化量的增幅 34.5%。IPA 链转移占新增死链约 47%，Mn 降至 54,206 g/mol。')
h('分子量反馈改变局部黏度，对出口指标影响小')
para('POLY11 从 07-A 分别重算，未叠加凝胶效应。用 Mw 的 0.70 次幂和 Đ 的 −0.105 次幂修正聚合引起的黏度增量，参考点为 07-A 出口。B 组最大黏度下降 17.6%，压降上升 0.74%，三维速度场相对差约 0.18%。出口参考点限制了局部修正幅度，该结论只适用于本次对数正态分布近似。')
h('回程直管比单个弯头更影响出口分子量')
pic('POLY12/diagnostic.png',5.76)
para('图 5    POLY12 固定 07-A 流场，仅限制动力学温度。回程直管中高于 75 ℃ 的体积为 25.59 mL。单独限温使 Mn 增加 8,578 g/mol，转化率下降 6.41 个百分点。未求解相应冷却边界，不能据此确定水浴设定。',True)
title('19   POLY13  原文条件与复现差距')
para('按 R32 实验 5 关闭放热，恢复温度相关密度、比热、导热系数和表 1 动力学。PP 外表面为 60 ℃。A 按补充材料式（56）印刷系数计算，B 只将 PP 导热系数改为 0.22 W/(m·K)。两组均不加凝胶或分子量黏度修正。')
smallrows([('论文模拟（约）',ref),('07-A',vals(r7)),('13-A 原式',vals(a)),('13-B 对照',vals(b)),('13-A 仅换三级增长',vals(kin[1]))])
hint()
pic('POLY13/section.png',5.4)
para('图 6    前三图温标相同。13-A 和 13-B 流体峰温分别为 60.00 ℃ 和 59.97 ℃。论文只给出温度边界，未提供内部温度场供逐点核验。',True)
para('13-A 仍比论文少 39.64 个百分点。固定其流场和温度场，换回 POLY07-A 的三级增长系数后，Mn、Mw 与论文相差约 +3.3% 和 −3.1%，转化率仍低 22.09 个百分点。只换回咬参数仅增加约 0.006 个百分点。')
para('13-A 与 07-A 同时改变热源、物性和动力学，不能把全部偏差归因于放热。原文公开条件下的转化率与分子量未能同时复现。',True)
s=d.add_section(WD_SECTION.NEW_PAGE);s.orientation=WD_ORIENT.LANDSCAPE;s.page_width=Inches(11.7);s.page_height=Inches(8.3)
s.left_margin=s.right_margin=Inches(.62);s.top_margin=Inches(.72);s.bottom_margin=Inches(.68);s.header_distance=Inches(.30);s.footer_distance=Inches(.28)
allrows=[]
def line(k,c,v,n):
 x,m,w,q=v
 raw=[k,c,x,x-ref[0],m,None if m==None else m-ref[1],w,None if w==None else w-ref[2],q,None if q==None else q-ref[3],n]
 allrows.append(raw)
 def fmt(v,n,sign=False):return '—' if v is None else format(v,('+' if sign else '')+',.'+str(n)+'f')
 return [k,c]+[fmt(a,f,i%2==1) for i,(a,f) in enumerate(zip(raw[2:10],[3,3,0,0,0,0,3,3]))]+[n]
hdr=['编号','计算条件或改动','X (%)','ΔX','Mn','ΔMn','Mw','ΔMw','Đ','ΔĐ','备注']
def page(name,desc,records,foot,first=False):
 title(name,not first)
 para(desc,True)
 t=d.add_table(rows=0,cols=11);t.autofit=False
 ws=[.66,1.96,.63,.69,.72,.73,.77,.75,.56,.61,1.96]
 for col,z in zip(t.columns,ws):col.width=Inches(z)
 for i,l in enumerate([hdr]+records):
  rr=t.add_row();tr=rr._tr.get_or_add_trPr();tr.append(el('w:cantSplit'))
  if not i:tr.append(el('w:tblHeader'))
  for j,(cc,a,z) in enumerate(zip(rr.cells,l,ws)):
   cc.width=Inches(z);sh=el('w:shd');sh.set(qn('w:fill'),'295267' if not i else ('DFEFEB' if l[0] in ('07-A','13-A','R32') else ('EDF3F6' if i%2 else 'F8FAFC')));cc._tc.get_or_add_tcPr().append(sh)
   p=cc.paragraphs[0];p.alignment=0 if j in (0,1,10) else 2
   pf=p.paragraph_format;pf.space_before=Pt(2.6);pf.space_after=Pt(2.6);pf.line_spacing=Pt(12.1)
   font(p.add_run(a),9.1,not i or j==0,'FFFFFF' if not i else '152A39')
 para(foot,True)
 para('统一参照    R32 实验 5 的模拟值。Δ = 本次结果 − 论文模拟值。ΔX 单位为百分点，Mn、Mw 及其差值为 g/mol，Đ 无量纲。图 9 读数及相关差值均为近似值。',True)
def only(x):return [float(x),None,None,None]
L=[line('R32','论文实验 5 的模拟结果',ref,'图 8、9 和正文第 548 页')]
for r in rows('POLY01/summary.csv'):
 L.append(line('01',('空管' if r['case']=='empty' else 'SMX')+'，等温 '+r['degC']+' ℃',only(100*float(r['X'])),'简化动力学，未求解链矩'))
for k,p in [('02','POLY02'),('03','POLY03_audit')]:
 r=result(p);v=vals(r);v[0]*=100
 L.append(line(k,'固定水流场，等温 60 ℃',v,'原文参数，17 个变量' if k=='02' else '修正回咬与三级增长'))
r6={r['case']:r for r in rows('POLY06/comparison.csv')}
for k,c in [('05','放热，式（49）更新流场'),('A','无放热，式（49）更新流场'),('B','放热，固定水流场'),('C','无放热，固定水流场'),('D','放热，式（48）更新流场')]:
 r=r6[k];L.append(line('05' if k=='05' else '06-'+k,c,vals(r),'等效热阻，峰温 %.2f ℃'%float(r['Tmax'])))
for k,p,c,n in [('07-A','POLY07A','共轭传热，放热，式（49）','固定外壁，后续对照基准'),('10-D','POLY10D','07-A 加入凝胶效应','峰温 93.09 ℃，模型假设'),('11-A','POLY11/A','07-A 加入 Mw 反馈','仅修正聚合黏度增量'),('11-B','POLY11/B','07-A 加入 Mw 和 Đ 反馈','对数正态近似'),('13-A','POLY13/A','无放热，原文表 1、式（56）','PP 导热系数存疑'),('13-B','POLY13/B','13-A 改为恒定 PP 导热','0.22 W/(m·K)')]:
 L.append(line(k,c,vals(result(p)),n))
page('20   聚合计算总表   /   三维主算例','以 POLY 编号索引。除注明的空管外均为 SMX。05 起入口 45 ℃、外部 60 ℃，05 和 06 用等效热阻，07 起计算壳体及 SMX 导热。敏感性与简化模型见续表。',L,'论文实验 5 的微波重量法和 NMR 实测转化率分别为 48.12% 和 41.90%。空管、不同温度和简化模型只作背景比较。破折号表示未计算。',True)
labels=dict(kd='引发剂分解',p='二级增长',pt='三级增长',a='二级向单体转移',at='三级向单体转移',b='回咬',g='β 断裂',l='向聚合物链转移',ss='二级同类终止',st='交叉终止',tt='三级同类终止',f='引发效率',tau='停留时间',I='引发剂浓度',ca='IPA 链转移常数',ce='EA 链转移常数',ds='二级同类歧化比例',dx='交叉歧化比例',dt='三级同类歧化比例')
title('20   聚合计算总表   /   POLY04 等温与动力学筛查')
para('两套动力学均用 600 s 理想平推流。前 14 行在 60 ℃ 下逐项扰动，后 9 行为单独工况。X 单位为 %，ΔX 为相对论文模拟 49.96% 的百分点差。',True)
look={(r['model'],r['parameter']):r for r in rows('POLY04_screen/screen.csv')}
vals4=[['单独改变的条件','02 降 10%','ΔX','02 增 10%','ΔX','03 降 10%','ΔX','03 增 10%','ΔX']]
def rec4(k,n,r,v):
 x=float(v);line('04',k+' '+n,only(x),r+'，理想平推流')
 return [f'{x:.3f}',f'{x-49.96:+.3f}']
for key in [k for model,k in look if model=='POLY02']:
 row=[labels[key]]
 for model in ['POLY02','POLY03']:
  for mod,sub in [('−10%','Xminus10_pct'),('+10%','Xplus10_pct')]:
   row+=rec4(model,labels[key]+mod,'60 ℃ 单项扰动',look[model,key][sub])
 vals4.append(row)
vals4.append(['单独工况','02 结果','ΔX','03 结果','ΔX','条件说明','','',''])
for y,z in zip(rows('POLY04_screen/POLY02.csv'),rows('POLY04_screen/POLY03.csv')):
 k=y['scenario'];assert k==z['scenario']
 n={'actual_tau':'停留时间 598.735 s','Wako_V65':'V65 分解参数'}.get(k,k.replace('C',' ℃'))
 note={'actual_tau':'按重建体积和入口流量计算','Wako_V65':'采用 Wako 参数'}.get(k,'仅更新温度相关速率，入口浓度不变')
 vals4.append([n]+rec4('POLY02',n,note,y['X_pct'])+rec4('POLY03',n,note,z['X_pct'])+[note,'','',''])
ws=[2.04]+[1.03]*8
t=d.add_table(rows=0,cols=9);t.autofit=False
for col,w in zip(t.columns,ws):col.width=Inches(w)
for i,row in enumerate(vals4):
 rr=t.add_row();rr._tr.get_or_add_trPr().append(el('w:cantSplit'))
 for cc,w in zip(rr.cells,ws):cc.width=Inches(w)
 if i>=15:rr.cells[5].merge(rr.cells[8])
 for j,(cc,txt) in enumerate(zip(rr.cells,row)):
  if i>=15 and j>5:break
  sh=el('w:shd');sh.set(qn('w:fill'),'295267' if i in [0,15] else ('EDF3F6' if i%2 else 'F8FAFC'));cc._tc.get_or_add_tcPr().append(sh)
  p=cc.paragraphs[0];p.alignment=0 if j==0 or (j==5 and i>=15) else 2
  p.paragraph_format.space_before=Pt(1);p.paragraph_format.space_after=Pt(1);p.paragraph_format.line_spacing=Pt(11)
  font(p.add_run(txt),9.2,i in [0,15],'FFFFFF' if i in [0,15] else '152A39')
para('02 和 03 分别指原始及修正动力学。POLY04 未单独报告分子量。70 ℃ 时转化率接近论文，但该温度高于论文设定的 60 ℃ 外壁温度。',True)
eight=rows('POLY08/screen.csv')
for idx,keys in enumerate([['kd','f','p','pt','b','g','a','at'],['ca','ce','l','ss','st','tt','ds','dx','dt']]):
 L=[]
 for k in keys:
  for v,lab in [('0.9','−10%'),('1.1','+10%')]:
   r=next(r for r in eight if r['key']==k and r['factor']==v)
   L.append(line('08',labels[k]+lab,vals(r),{'p':'联动溶剂和 IPA 转移','pt':'联动溶剂和 IPA 转移','ca':'IPA 投料不变','f':'基准效率为 0.5'}.get(k,'单项扰动')))
 page('20   聚合计算总表   /   POLY08 '+['增长与转移','终止与链转移'][idx],'固定 07-A 的面通量和温度场，重新求解组分与矩。每行只改一项，±10% 为相对变化。表内差值统一相对论文，不能直接解释为单项参数的作用。',L,'固定场基准为 X 47.606%、Mn 69,129、Mw 172,179、Đ 2.491。降低和提高参数的两行均与这一基准独立比较。数据来自 POLY08/screen.csv。')
L=[]
for r,(c,n) in zip(rows('POLY09/runs.csv'),[('原常数 0.00141','07-A 固定场复算'),('双通道 ΔE = −16.5','温度斜率下界情景'),('仅二级 ΔE = +25.5','三级仍用固定比值'),('双通道 ΔE = +25.5','温度斜率上界情景'),('Ketelsen 常数 0.00245','文献转述值'),('Meisel 表 8','跨体系直接代入'),('Meisel 表 9','三级转移接近关闭')]):
 L.append(line('09',c,vals(r),n))
for r in rows('POLY12/screen.csv')[1:]:
 L.append(line('12',dict(outlet_pipe='出口细管',outlet_base='底座及收缩段',return_leg='回程直管',upper_bend='顶部第二弯',all='全反应器',whole_return='整个回程侧')[r['key']]+'限温 70 ℃',vals(r),'只限制动力学温度'))
for r,c in zip(kin,['原文表 1','只换三级增长','只换回咬','同时换两项']):
 L.append(line('13-K',c,vals(r),'固定 13-A 流场和温度'))
page('20   聚合计算总表   /   固定场诊断','09 和 12 使用 07-A 固定场。09 的 ΔE 单位为 kJ/mol，以 80 ℃ 为参考温度。13-K 将表 1 的相应参数换为 07-A 使用的值，未反馈至动量和能量方程。',L,'09 的斜率是候选情景，未进行同配方拟合。12 的每一行独立计算，不累计限温区域。13-K 的基准与 13-A 出口结果吻合。')
L=[]
for r in rows('POLY13/plug.csv'):
 if float(r['dt'])==.01:L.append(line('13-P','等温 '+r['temperature_C']+' ℃，600 s',vals(r),'表 1 参数，步长 0.01 s'))
page('20   聚合计算总表   /   理想平推流核查','13-P 采用表 1 参数，温度恒定，未求解三维流动。第 9～10 节已记录的 POLY04 等温筛查与该表用途相同，但入口密度和动力学版本不同。',L,'数据来自 POLY13/plug.csv。60 ℃ 时将步长从 0.1 s 缩小至 0.01 s，转化率相差不足 0.0001 个百分点。')
h('复现范围与数据来源')
para('按原文补充材料式（56）代入 45～60 ℃ 对应的开尔文温度，PP 导热系数为 12.38～13.66 W/(m·K)。式（57）产生负比热，稳态固体方程没有蓄热项，未使用该值。式（53）四次项按参数表 E 处理。密度线性式按摄氏度计算。')
para('13-A 用时 250 s，13-B 用时 295 s。总能量相对残差绝对值分别为 7.34×10⁻⁶ 和 1.73×10⁻⁹。最终 50 步两组转化率变化均不足 0.0001 个百分点。收敛只反映数值稳定性。项目采用重建几何和 OpenFOAM，网格、离散、物性解释及歧化参数仍可能与原 COMSOL 工程不同。')
para('Klages 等（2022）补充图 S2 的 0.71574 与 1.9192 取整后恰为式（49）的 0.72 与 1.92。拟合样品 1～3 未加入 IPA。系数吻合不能保证入口黏度可靠。07-A 场上，两组系数给出的黏度仅差 0.60%～0.69%。')
para('主要数据    POLY06/comparison.csv、各组 result.json、POLY08 和 POLY12 的 screen.csv、POLY09/runs.csv、POLY13/kin.csv 与 plug.csv。各次计算均保留独立目录。',True)
p=para('文献    ',True);link(p,'Hapke 等（2021）原论文','https://doi.org/10.1007/s41981-021-00154-5');link(p,'    Klages 等（2022）黏度校正','https://doi.org/10.1002/marc.202100620')
with open('work/R32_table.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['POLY 编号','计算条件或改动','X (%)','ΔX (百分点)','Mn (g/mol)','ΔMn (g/mol)','Mw (g/mol)','ΔMw (g/mol)','Đ','ΔĐ','备注'])
 for r in sorted(allrows,key=lambda r:0 if r[0]=='R32' else int(r[0][:2])):w.writerow([round(x,6) if isinstance(x,float) else x for x in r])
print(len(allrows))
d.save('work/R32_close.docx')

