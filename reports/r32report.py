from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement as el
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from pathlib import Path
base=Path('outputs/Polymer-ReactorLab')
d=Document();s=d.sections[0]
s.page_width=Inches(8.5);s.page_height=Inches(11)
s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=Inches(1)
def font(r,size,b=False,color='152A39'):
 r.font.name='Times New Roman';r.font.size=Pt(size);r.bold=b;r.font.color.rgb=RGBColor.from_string(color)
 r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'微软雅黑' if b else '宋体')
for n,sz in [('Normal',12),('Heading 1',15),('Title',18)]:
 st=d.styles[n];font(st,sz,n!='Normal','000000');st.paragraph_format.line_spacing=1.1
 st.paragraph_format.space_after=Pt(6);st.paragraph_format.space_before=Pt(10 if n=='Heading 1' else 0)
 for b in st.element.xpath('./w:pPr/w:pBdr'):b.getparent().remove(b)
font(s.header.paragraphs[0].add_run('Polymer-ReactorLab     /     R32 反应器复现                                      2026 年 12 月 18 日'),10,False,'51697A')
p=s.footer.paragraphs[0];p.alignment=1;f=el('w:fldSimple');f.set(qn('w:instr'),'PAGE');p._p.append(f)
def para(x,small=False):
 p=d.add_paragraph();font(p.add_run(x),10 if small else 12,False,'475F71' if small else '152A39');return p
def h(x):d.add_heading(x,1)
def title(x,new=True):
 p=d.add_paragraph(style='Title');p.paragraph_format.page_break_before=new;font(p.add_run(x),18,True,'000000')
def table(lines,widths):
 t=d.add_table(rows=0,cols=len(widths));t.autofit=False
 for c,w in zip(t.columns,widths):c.width=Inches(w)
 for i,l in enumerate(lines.split('/')):
  r=t.add_row()
  if i==0:r._tr.get_or_add_trPr().append(el('w:tblHeader'))
  for j,(c,a,w) in enumerate(zip(r.cells,l.split('|'),widths)):
   c.width=Inches(w);sh=el('w:shd');sh.set(qn('w:fill'),'295267' if i==0 else ('EDF3F6' if i%2 else 'F8FAFC'));c._tc.get_or_add_tcPr().append(sh)
   p=c.paragraphs[0];p.alignment=2 if j else 0;p.paragraph_format.space_before=Pt(4);p.paragraph_format.space_after=Pt(4)
   font(p.add_run(a),10.5,i==0,'FFFFFF' if not i else '152A39')
def pic(path,w):
 p=d.add_paragraph();p.alignment=1;p.paragraph_format.space_after=Pt(2);p.add_run().add_picture(str(base/path),width=Inches(w))
def link(p,t,url):
 a=el('w:hyperlink');a.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True));r=p.add_run(t);font(r,10,False,'145A85');r.underline=True;a.append(r._r);p._p.append(a)
title('R32 管式反应器复现与聚合计算总结',False)
para('本项目先用水和 KCl 示踪剂检查反应器内的流动，再用固定流场计算丙烯酸正丁酯（BA）聚合。加入浮力后，两种反应器的出口响应更接近实验。聚合计算仍有明显偏差，17 个变量的模型预测转化率为 10.57%，论文模拟为 49.96%。')
h('01   三维几何重建与稳态流场')
para('根据论文尺寸重建空管和静态混合器（SMX）反应器，SMX 每侧 6 个元件。因未取得原始 CAD，部分细节采用推定尺寸。V2 修整短边和畸形三角面，保留自交检查。两个流体域均通过 OpenFOAM 网格检查。')
para('采用 20 ℃ 水、层流、壁面无滑移、入口定体积流量和出口定压条件。用 simpleFoam 求解稳态流场，按各自流体体积设置流量，使名义停留时间均约为 600 s。')
table('基准流场|网格单元数|体积 (mL)|流量 (mL/min)|V/Q (s)/空管|222,039|175.54|17.56|599.81/SMX|455,603|121.84|12.21|598.74'.replace('mL/min','mL min⁻¹').replace('V/Q','停留时间'),[1,1.35,1.25,1.5,1.4])
h('02   RTD01 无重力示踪剂基准')
para('固定稳态速度场，入口 KCl 浓度由 0 阶跃至 20 mol/m³。以一阶迎风格式计算至 14,400 s，扩散系数为 1.89 × 10⁻⁹ m²/s。F 为流量加权出口浓度与入口阶跃幅度之比，t10、t50、t90 分别表示 F 首次达到 10%、50%、90% 的时间。')
table('反应器|t10 (s)|t50 (s)|t90 (s)|均值 (s)|标准差 (s)/空管|302.4|478.6|1,075.9|599.8|350.4/SMX|453.5|556.6|795.0|598.7|163.7',[1.1,1,1,1.1,1.1,1.2])
para('两组平均停留时间接近。SMX 使中间 80% 响应的时间跨度从 773.5 s 缩短到 341.5 s，但这一变化方向与论文实验相反，因此进一步检查浮力影响。')
p=para('参考资料    ',True);link(p,'Hapke 等，J. Flow Chem. 11, 539–552 (2021)，正文及补充材料','https://doi.org/10.1007/s41981-021-00154-5')
title('网格测试与重力耦合示踪剂计算')
h('03   RTD02 网格加密与并行性能测试')
para('空管生成 22.2、45.0、88.1 万单元网格，SMX 生成 45.6、87.1、159.4 万单元网格。为缩短计算时间，空管粗网格示踪计算在 250.95 s 暂停，SMX 细网格稳态求解未完成。六组曲线未全部获得，尚未证明网格无关性。')
para('在约 45 万单元上测试并行与压力求解设置。由 4 进程原配置改为 10 进程优化配置后，空管启动耗时由 21 s 降至 10 s，SMX 由 18 s 降至 8 s。短测只覆盖启动阶段。')
h('04   RTD03  浮力使出口响应提前')
para('保留完整三维结构，空管和 SMX 分别用 118,166 和 242,270 个单元。按论文式 19 计算浓度引起的密度差，用 Boussinesq 近似耦合浮力与流动。采用 limitedLinear 格式，最大目标 Courant 数为 1，10 进程自适应推进至 900 s，共耗时 4 小时 53 分。')
pic('RTD03/comparison/comparison.png',5.55)
para('图 1  上排为出口响应，下排为相对两次实验平均值的偏差。参考曲线取自论文图 5a、6a。',True)
para('空管和 SMX 的 t50 分别为 319.4 和 429.3 s，接近实验均值 325.6 和 460.9 s。但 900 s 时出口只达到 85.8% 和 91.4%。空管还出现短时浓度回落，不能直接将曲线导数解释为概率密度。网格与格式也有变化，改善不能全部归因于重力。')
title('从简化动力学到 17 个输运变量')
h('05   POLY01  固定流场下的简化聚合')
para('采用论文表 3 实验 5 的配方。BA、乙酸乙酯、异丙醇（IPA）和引发剂 V65 的质量分数分别为 40%、49.8%、10% 和 0.2%。按均匀预混进料，复用 RTD01 的水流场，扩散系数沿用 1.89 × 10⁻⁹ m²/s。')
para('模型包括引发剂分解、链引发、增长、向单体转移及终止。二级自由基采用局部准稳态近似。用进出口单体摩尔流量之差计算转化率，六组稳态求解合计约 79 s。')
table('全域等温条件|空管转化率|SMX 转化率|理想平推流对照/20 ℃|1.60%|1.60%|1.60%/45 ℃|14.85%|15.12%|15.21%/60 ℃|40.14%|42.11%|42.71%',[1.8,1.4,1.5,1.8])
para('理想平推流对照按 SMX 停留时间计算。45 ℃ 和 60 ℃ 分别取论文入口温度与水浴温度，每行均为独立的等温工况。',True)
para('60 ℃ 下 SMX 比空管高约 1.96 个百分点。SMX 结果接近论文 NMR 实验的 41.90%，但尚未包含三级自由基与真实传热过程，单个数值接近不足以验证模型。')
h('06   POLY02  加入链转移、回咬和分子量矩')
para('保留 455,603 单元的 SMX 固定流场，采用 60 ℃ 等温、12.21 mL/min、扩散系数 1 × 10⁻⁹ m²/s。根据补充材料式 21–38，求解 5 个低分子变量及 4 类链的零至二阶矩，采用 Hulburt–Katz 三阶矩闭合。加入向 IPA、溶剂和聚合物转移、回咬、β 断裂、偶合与歧化。')
table('模型结果|BA 转化率|Mn (g/mol)|Mw (g/mol)|分散系数 Đ/POLY02|10.57%|69,635|140,556|2.018/论文模拟|49.96%|约 93,000|约 216,000|约 2.34'.replace('g/mol','g mol⁻¹'),[1.4,1.2,1.3,1.4,1.2])
para('Mn、Mw 分别为数均和重均分子量，论文分子量及分散系数由图 9 估读。模型经 616 轮迭代收敛，CPU 用时约 90 s。出口转化率比论文模拟低 39.39 个百分点。',True)
title('偏差分析与后续验证')
pic('POLY02/fields.png',5.55)
para('图 2  POLY02 的 SMX 中心截面。左下进料、右下出料。分子量根据局部死链矩计算。',True)
h('07   零维动力学敏感性计算')
para('为区分流动与动力学的影响，用独立的刚性常微分方程求解器计算理想平推流。基准温度 60 ℃，反应时间 600 s。各组只改变表中所列条件，未重新拟合三维模型。')
table('对照条件|BA 转化率/完整动力学基准|10.67%/回咬系数降至原值的 10% 或关闭|31.30% 或 41.52%/三类终止系数同时降至原值的 10% 或 1%|26.92% 或 54.30%/等温温度降至 45 ℃|3.02%/反应时间延长至约 5,018 s|49.96%',[4.6,1.9])
h('结论与优先核查项')
para('三维与零维的基准转化率只差约 0.10 个百分点。当前算例中，回咬形成的三级自由基占出口活性链约 98.2%。优先核对三级增长和回咬系数的单位、终止速率定义及黏度修正。敏感性测试不能证明降低系数具有物理依据。')
p=para('论文模拟包含传热和变物性流动，本次使用固定水流场。歧化比例采用 ',True);link(p,'RSC 补充材料第 2 页','https://www.rsc.org/suppdata/d2/py/d2py00225f/d2py00225f1.pdf#page=2');font(p.add_run(' 所列 BA 假设，未确认与原作者实现一致。真实溶液流场及多物理场耦合尚未计算。'),10)
d.save(base/'R32_summary.docx')

