exec(open('work/r32report.py',encoding='utf-8-sig').read().split("title('R32")[0])
import shutil
backup=base/'before_POLY03'
backup.mkdir(exist_ok=True)
for ext in ['docx','pdf']:
 file=base/('R32_summary.'+ext)
 if not (backup/file.name).exists():shutil.copy2(file,backup/file.name)
d=Document(backup/'R32_summary.docx')
d.paragraphs[1].runs[0].text='本项目先用水和 KCl 示踪剂检查反应器流动，再用固定流场计算丙烯酸正丁酯（BA）聚合。加入浮力后，出口响应更接近实验。按文献 35 的公开中心值复算后，SMX 出口转化率由 10.57% 升至 28.58%，仍低于论文模拟的 49.96%。'
d.paragraphs[32].runs[0].text='POLY02 基准结果与核查方向'
d.paragraphs[33].runs[0].text=d.paragraphs[33].text.replace('当前算例中','POLY02 中')
title('08   POLY03 参数核查与三维复算')
para('POLY02 代码与 R32 表 1 一致。核对参考文献 35 后发现，回咬速率几乎不变，三级自由基增长速率系数在 60 ℃ 下却相差 7.63 倍。下表保留两套参数，便于区分论文基准与本次敏感性试验。')
h('参数来源与单位换算')
p=para('来源    ',True);link(p,'Vir 等（2019），Polymer Chemistry 10, 4116–4125，出版社摘要','https://pubs.rsc.org/en/content/articlelanding/2019/py/c9py00623k')
table('参数|R32 表 1|文献 35 中心值/回咬指前因子 (s⁻¹)|5.380 × 10⁷|5.376 × 10⁷/回咬活化能 (kJ mol⁻¹)|30.6|30.6/60 ℃ 回咬速率 (s⁻¹)|857.23|856.56/三级增长指前因子 (m³ mol⁻¹ s⁻¹)|1,580|1,982.76/三级增长活化能 (kJ mol⁻¹)|35.1|30.1/60 ℃ 三级增长系数 (m³ mol⁻¹ s⁻¹)|0.004959|0.037842',[3.32,1.38,1.8])
para('未取得文献 35 的全文参数表。按摘要的 Arrhenius 语境，将三级增长的对数项 14.5 解释为 ln A。先取自然指数，再将升换成立方米，即 A = exp(14.5) × 10⁻³。两组参数的差异不足以认定 R32 存在笔误。',True)
h('逐项替换与三维结果')
para('在 60 ℃、600 s 的零维对照中，原参数得到 10.67%。仅替换回咬参数仍为 10.67%，仅替换三级增长参数则升至 29.00%。按模型定义，后者还会改变三级自由基向溶剂及 IPA 转移的速率。')
para('三维复算沿用实验 5 的进料、455,603 个单元、固定流场和 17 个输运变量。只替换上述两组参数，保留原 β 断裂参数。计算经 631 轮收敛。')
table('方案|转化率|Mn (g mol⁻¹)|Mw (g mol⁻¹)|分散系数 Đ/POLY02 基准|10.57%|69,635|140,556|2.018/POLY03 复算|28.58%|97,026|206,057|2.124/R32 论文模拟|49.96%|约 93,000|约 216,000|约 2.34',[1.42,1,1.39,1.42,1.27])
para('复算后，回咬三级自由基占比由 98.20% 降至 91.42%。两项分子量与论文图 9 估读值的相对偏差均约为 4%–5%，但转化率仍低 21.38 个百分点。后续应核实文献 35 全文参数及黏度对终止速率的影响。')
d.save(base/'R32_summary.docx')
