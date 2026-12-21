# POLY06 四组对照
WSL 工作目录 ~/Polymer-ReactorLab/POLY06。四组各 200 轮，8 进程逐组执行。A 关闭放热并用式49，B 开放热且固定水流场，C 关闭放热且固定水流场，D 开放热并用式48。05 是原有对照。固定流场压降仅供水力参考。热源关闭时反应仍在进行。
comparison.csv 的 X、hot、Iused、term 用百分数，依次为出口转化率、100 ℃及以上体积分数、引发剂消耗率、终止对死链生成的贡献。温度 ℃，压力 Pa，热流 W，QwallOut 正值代表向外散热。Xerr 为源项积分减出口转化率（小数），Eerror 为热量不平衡除以放热和对流焓增绝对值中较大者，deltaX50 是最后 50 轮的转化率差（小数）。
A–D 子目录含 history.csv（X 为小数）、结果 JSON、日志及 fields.npz（C 坐标 m，V 体积 m³，U 速度 m/s，T 温度 ℃，X 转化率小数，p 表压 Pa，nu 运动黏度 m²/s，Y 同 POLY03 列序）。B、C 的 nu 是原始水流场常数，忽略运行历史中的黏度诊断列。
在新的空目录解压 replay.tar.gz，以 OpenFOAM 2606 运行 bash replay.sh。独立包包含初始网格、场和求解器。后处理 audit.py、plot.py 依赖原 WSL 项目 RTD01、POLY02、POLY05，在 POLY06 目录执行 python3 -s audit.py 05 A B C D 和 python3 -s plot.py。setup.py 与 run.sh 是初次构建记录，不用于在已有结果上重跑。
结果限于稳态单液相、SMX 绝热、等效壁面热阻模型。高温区相态、固体导热和网格敏感性未验证。
