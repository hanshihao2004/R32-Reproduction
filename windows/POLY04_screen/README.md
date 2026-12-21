# POLY04 转化率参数排查
在本目录用 Python 3、numpy、scipy 执行 python3 screen.py。rates_source.txt 保存 POLY02 原始核验脚本，仅载入求解前的定义。两个基准均与上次保存的平推流转化率核对过。
实验 5，60 ℃，600 s，17 变量理想平推流。screen.csv 为各参数单独降低和提高 10% 的出口转化率（%）。elasticity 为中心差分相对灵敏度。kd 分解，p、pt 二级和三级增长（联动相应溶剂和 IPA 转移），a、at 单体转移，b 回咬，g β 断裂，l 聚合物转移，ss、st、tt 同类与交叉终止，f 引发效率，I 入口引发剂浓度，tau 停留时间。kd、b、g 单位 1/s，其他速率系数 m³/(mol s)，I 为 mol/m³，tau 为 s。
POLY02.csv 和 POLY03.csv 分别记录替换 V65 分解参数、单独采用三维体积流量比 598.735 s、各等温情景的结果。变温仅更新所有 Arrhenius 速率，入口浓度保持不变。非三维热耦合计算。
R32 表 1–3 和补充式 21–26。二级增长按 https://doi.org/10.1002/macp.200400355 核对，V65 对照 https://labchem-wako.fujifilm.com/us/product/detail/WAKUW01LB-V65.html 。POLY03 用 https://doi.org/10.1039/C9PY00623K 摘要的对数项作为 ln A，仅为敏感性方案。
优先检查温度场与三级增长参数来源。停留时间、V65 分解参数的实际差异分别只改变 POLY03 约 -0.05、+0.11 个百分点。70 ℃ 等温结果接近文献不能作为采用该温度的依据。
