# POLY09  丙烯酸正丁酯向异丙醇链转移
## 结论
现有数据不足以唯一确定 R32 的 BA/乙酸乙酯/IPA 体系中分自由基类别的 Arrhenius 常数。原式作为参考，保留 80 ℃ 比值、只变二级转移温度斜率作为候选。以下所有新结果仅在 POLY07-A 固定温度和面通量下计算，不更改既有模型。
## 证据等级
- [Nandi 等 1982](https://doi.org/10.1002/macp.1982.021830611) 在 80 ℃ 测定。原始表格未直接取得。R32 表 2 及 [Meisel 2021 第51页](https://ediss.sub.uni-hamburg.de/bitstream/ediss/9233/1/Dissertation_NMeisel.pdf#page=59) 引用 0.00141。Meisel 同页转述 Ketelsen 对 BA 均聚重新估计为 0.00245，未核实其独立实验详情。
- [Klages 等表 1、图 2](https://onlinelibrary.wiley.com/doi/full/10.1002/marc.202100620) 的 BA 在乙酸乙酯中聚合，夹套 70 ℃、40 wt% BA 和 0/4/8 wt% IPA 较接近本项目。其模型将两类自由基的 IPA 转移均设为相应增长系数乘 0.00141。未独立测出温度斜率。
- [庚烷研究式 2 附近](https://www.academia.edu/13863862/Criteria_for_the_preparation_of_cross_linked_poly_meth_acrylate_microparticles_by_solution_free_radical_polymerization) 的 70 ℃ 近似值 0.00185 依赖假定转化率等条件，不与 Nandi 跨溶剂拟合。
- [Meisel 学位论文表8](https://ediss.sub.uni-hamburg.de/bitstream/ediss/9233/1/Dissertation_NMeisel.pdf#page=61) 由转移常数和增长系数推算的表观参数。下列 A 单位 L mol⁻¹ s⁻¹，E 单位 kJ mol⁻¹。二级 (4.90e8,43.4)，三级 (3.55e7,54.1)。[表9](https://ediss.sub.uni-hamburg.de/bitstream/ediss/9233/1/Dissertation_NMeisel.pdf#page=63) 分类别拟合二级 (336,1.4)，三级 (1260,265)。均为 BA/EHA 共聚、IPA 作溶剂背景。[表12](https://ediss.sub.uni-hamburg.de/bitstream/ediss/9233/1/Dissertation_NMeisel.pdf#page=75) 列出 75/80/85 ℃ 时体系拟合 C 分别 0.00399/0.00411/0.00460，不能视作本项目均聚实测值。表9三级项在 80 ℃ 换算仅约 8.03e−40 m³ mol⁻¹ s⁻¹，近乎关闭。不能据此认定真实三级自由基不会发生转移。
## 可复算模型
T 用 K。k_tr,i = k_p,i C_i，C_i = 0.00141 exp[−1000 ΔE_i/R (1/T−1/353.15)]，R=8.314462618。ΔE_i=Etr,i−Ep,i，以 kJ/mol 计。将 Nandi 的比值作为参考假设，不主张它是纯 EA 体系测量值。浓度项仅计一次，速率为 [IPA] Σ k_tr,i [R_i]。在不同比例溶剂中应重新识别参考比值与斜率，现无足够数据拟合独立溶剂系数。
- R32 行对应 POLY07-A 的原 IPA 比值，其余均使用 POLY07-A 修正动力学。slope25.5_secondaryOnly 采用 43.4−17.9=25.5，三级保持固定比值。合成的二级 A=1.84187e5 m³ mol⁻¹ s⁻¹，E=43.4，与直接套用表8不同。
- slope25.5、slope-16.5 将同一斜率用于两类自由基，作边界情景（负差值来自 1.4−17.9），不是置信区间。Meisel8/9 直接替换两条 IPA 反应的速率。Ketelsen 为常比值对照。runs.csv 的斜率列仅用于 slope 行，其余为占位零。
- 原三维固定场 455603 单元，17 变量逐一重算。最接近论文 Mw 的正斜率共用方案给出 215831 g/mol，但 Mn=76349 和 Đ=2.827，与论文图估读约 93000 和 2.34 仍有差距。单个指标接近不足以确认温度斜率。建议在相同 BA/EA 配方、多个温度下分别改变 IPA 水平，采用低转化率 Mayo 斜率并控制背景链转移，拟合 ln C 对 1/T，再用独立温度和分子量分布验证。没有自由基分型信息时只报告表观参数。
## 运行
在 WSL 新目录解压 replay.tar.gz。输入为 POLY08 保存的输运矩阵及 POLY07-A 基准场。rates.csv 中 k 为 m³ mol⁻¹ s⁻¹，C 无量纲。runs.csv 的 Xpct 为百分数，Mn、Mw 为 g/mol。rates.py 依赖 Python、NumPy、Matplotlib 和 Windows 微软雅黑。
    g++ -O3 -march=native -std=c++17 -fopenmp ipa.cpp -o ipa
    ./ipa >runs.csv
    python3 rates.py

