# Polymer-ReactorLab · R32 几何 V2

打开 R32_V2.html 可离线查看八种视图。models/fluid.stl 使用毫米，fluid_m.stl 使用米，二者均已单独检查。reactor.stl 为实体。empty_fluid 是空管对照。其他分件为独立优化的展示件，正式划网格使用整体流体域，勿拼合展示件。延续 V1 的文献尺寸与推定结构，未获得原作者 CAD。geometry.json 记录 V1 标称尺寸，实体局部坐标以 V2 STL 为准。

## 几何调整

保留原始 V1；本版在其三角面上做局部修改。按拓扑连接性和法向约束筛选折叠候选，分级合并短于 0.065 mm 的边，优先保留偏离原平面较小的位置。对近共面三角形翻边，改善最差面形。对投影高度低于 0.025 mm 的薄长三角形进行局部调整，该步单点位移限制 0.014 mm。最后采用边长倒数加权的邻域平滑，单步位移限制 0.001 mm。上述限值不等于全流程累积误差。未关闭自交检查，未放宽 OpenFOAM 的检测容差。

|主流体域|V1|V2|
|---|---:|---:|
|三角面|71920|63420|
|最短边 mm|0.000244141|0.0740051|
|最小面质量指标|9.79e-11|2.26e-8|
|体积 mL|122.09104|122.08087|
|OpenFOAM 自交报告数|421|0|
|CGAL 自交|无|无|

原始报警不能证明存在 421 个真实穿插。优化后检查一致。CGAL 使用精确谓词，OpenFOAM v2606 使用 surfaceCheck -checkSelfIntersection。双向采样各网格所有顶点和三角形重心，求其到另一网格最近三角面的距离。V1 至 V2 共 105950 点，99 分位 0.00659 mm，最大 0.03708 mm；反向共 93200 点，99 分位 0.00486 mm，最大 0.01388 mm。是采样结果，不等于严格 Hausdorff 上界。仍有细长三角面，不能据此断言所有薄板厚度完全不变。

## 试网格

trial 为主流体域的 snappyHexMesh 初步切割网格，背景 1 mm，近表面一级加密至 0.5 mm。455603 单元，一个连通区域，体积 121.9034 mL，最大非正交角 25.24°、最大偏斜度 0.3333，checkMesh 通过。端口和壁面暂属同一个 tube 区域，没有贴体吸附、边界层或流动计算。该网格只验证可导入、体网格质量和总体连通性，不足以确认 0.8 mm 斜板和 0.3 mm 端条均已精确解析。正式计算前须划分端口、局部加密、贴体和验证网格独立性。

## 复算

WSL Ubuntu 22.04，系统 Python 3 + NumPy，g++、CGAL、GMP、MPFR，OpenFOAM v2606。进入本包根目录，运行 `bash rebuild.sh ~/Polymer-ReactorLab/release/models`，从 V1 在随机新目录重新生成并检查。查看器用 viewer.py、page.txt 和 package 内 Three.js r128 制作。试网格若需重算，复制 trial/system、trial/run.sh 至同级新目录，在该新目录运行 bash run.sh。trial 内附原网格和日志，可用 ParaView 打开 trial/R32.foam。所有检查结果见 checks 与 trial/log.check。
