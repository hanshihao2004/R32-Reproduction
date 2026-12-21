# RTD03 · 粗网格三维重力耦合

WSL Ubuntu-22.04 中的 /home/han123/Polymer-ReactorLab/RTD03 是运行目录。保留 RTD01 和 RTD02。OpenFOAM v2606，先空管后 SMX，各自使用 10 个 MPI 进程。每个算例独立从纯水稳态场开始，目标 900 s。progress.md 每分钟刷新，empty.csv 和 smx.csv 随运行更新，pilot_ 开头的文件仅为短测。结束后生成各自的 JSON 和 RTD03.png。若使用 Excel 锁住 CSV，关闭该文件后等待下一次刷新。

|结构|单元数|体积 mL|流量 mL/min|稳态迭代|最大偏斜度|
|---|---:|---:|---:|---:|---:|
|空管|118166|175.485|17.56|106|1.62|
|SMX|242270|121.125|12.21|88|3.65|

使用已有完整三维 STL，表面细化一级，均通过 checkMesh，流体域连通。粗网格可能低估板片阻力和近壁浓度梯度，未验证网格无关性。采用 buoyantBoussinesqPimpleFoam，将温度标量 T 映射到归一化 KCl 浓度 C/20，入口阶跃至 20 mol/m³。20 ℃，密度模型 998.2 + 1.491 T kg/m³，密度变化仅用于浮力，g 沿 −Z，大小 9.81 m/s²。运动黏度 1.004e−6 m²/s，扩散系数 1.89e−9 m²/s。PIMPLE 两次外迭代，每次两次压力校正。浓度对流采用 Gauss limitedLinear 1，梯度 cellLimited Gauss linear 1。Euler 自适应时间步，初始设定 0.003 s，目标 maxCo 1，步长上限 0.1 s。Co 为调步目标，实际值可能略超。每 30 s 保存分区场。

短测约 1.5 s，空管和 SMX 的浓度比最高值分别为 1.000409、1.000000042，最大出口流量相对误差均小于 2e−8。此检查仅覆盖启动阶段。F 为流量加权出口浓度比。CSV 记录原始步长的导数，图采用 1 s 插值后求导。浮力可能导致非单调响应，导数不保证为概率密度。未跨越的阈值时间留空。累计对流收支偏差未纳入入口扩散通量。900 s 截止不能给出完整长尾或无截断均值。

如系统中断，先检查最新时间分区完整性。在运行目录执行 bash launch.sh 可从最新完整场续算（首次存盘前从零开始），另一个终端执行 bash watch.sh 恢复监测。全新复算仅在新目录进行，先设置 destination 文件内容为可写输出目录绝对路径，再用 bash prepare.sh、bash test.sh、python3 -s check.py、bash launch.sh。launch.sh 和 watch.sh 的工作路径需对应新目录。
