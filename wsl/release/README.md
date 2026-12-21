# Polymer-ReactorLab · R32 三维几何复现 v1.0

直接用支持 WebGL 的浏览器打开 R32.html，全部资源已内嵌。左侧切换八个视图。STL 坐标单位均为毫米；用于以米为单位的工具时缩放 0.001。当前为几何重建，未生成 CFD 体网格，未做 RTD 或反应计算。

## 基准与解释

Hapke, Luinstra & Zentel (2021), [Optimization of a 3D-printed tubular reactor for free radical polymerization by CFD](https://doi.org/10.1007/s41981-021-00154-5)，正文第 540–541 页图 1、图 2、公式 (1) 和 SI 第 13 页图 2。原 PDF 未随包分发。

- 文中明确的尺寸包括竖管和顶部弯管内径 25、进出口内径 6、板角 45°、宽 25/6、节距 50/7、厚度 0.8、两侧各 0.3 的打印支撑条。斜板高度按 50/7 和 100/7 实现，端条另计。相邻元件旋转 90°。主模型每侧 6 个大型元件，每侧 3 条托鳍。坐标 z 沿竖管，第一层从 z=0 开始，堆叠高度 89.3143，中心 x=±25.925。两端口在底部，几何对称，可约定左进右出。
- 式 (1) 固定项为 48.4624 mL，但分项 2×6.5327+35.297=48.3624 mL，相差 0.1 mL。按 12 个元件代入式 (1) 得 122.2288 mL，按分项得 122.1288 mL。按每侧 6 个直接代入只得到 85.3456 mL。本版采用图示每侧 6 个，共 12 个，以正文实验体积 122.1 mL 作比较。
- 基于图示和分项容积推定的尺寸包括壁厚 2、顶部弯头半径 17.5、中央直段 16.85、排气支管内径 4、端条宽度 1.18、底部锥段高度 10、等径段 7.115、托鳍尺寸及接头走向。顶部排气口按封闭盲端处理。底部接头、支座外形和上部排气附件已简化，未还原螺纹及实物打印变形。空管直段按 175.7 mL 反算为 129.400 mm，不装托鳍。容积参与几何推定，吻合程度不能独立证明形状准确。模型不是原厂 CAD 或施工图。
- 斜板按六条交替倾斜带实现。为稳健布尔运算，板宽留 0.001 mm 搭接，端条接合处留 0.001 mm 搭接，切削体径向超出内壁 0.12 mm；输出为三角面表示。几何参数见 geometry.json，固定细节见 build.py。

## 模型与复核

| models 文件 | 内容 |
|---|---|
| reactor.stl / cutaway.stl | 含内件实体及偏轴 0.031 mm 的纵剖展示件 |
| fluid.stl | 混合反应器封口流体域 122.09104 mL |
| small.stl / large.stl | 小、大 SMX 单元 |
| shell.stl / fins.stl / stack.stl | 壳体、六根托鳍、两组混合芯，供分件展示 |
| empty_fluid.stl / empty_reactor.stl | 175.700 mL 空管流体域与实体 |

本版顶部内腔 35.28577 mL，单个底座内腔 6.53293 mL。models/checks.json 记录各部件体积、包围盒、面片及连通分量。主流体域连通分量为 1，退化面和非双邻面边都为 0。CGAL 精确谓词检测 10 个二进制 STL 均闭合且未检出自交，见 CGAL.txt。OpenFOAM v2606 的 surfaceCheck 也判定流体域封闭、单连通、法线一致，但额外的 -checkSelfIntersection 在 421 处报告疑点，见 OpenFOAM.txt 和 flagged_points.obj。两种检测结论有差异，尚未确认原因。正式划网格前需复查这些点和细长三角形、处理端口分区并检查体网格。不可据此声称已通过 CFD 验证。

## 重建

当前 WSL 工程的交付版本在 ~/Polymer-ReactorLab/release，父目录的试验文件不参与交付。使用 Ubuntu 22.04、Python 3.10、NumPy 1.21.5、manifold3d 4.0.0。进入 release 后运行以下命令，目标目录须不存在。

```bash
../.venv/bin/python -s generate.py new_models
g++ -std=c++17 -O1 audit.cpp -lgmp -lmpfr -o audit
./audit new_models/*.stl
source /usr/lib/openfoam/openfoam2606/etc/bashrc
surfaceCheck -checkSelfIntersection new_models/fluid.stl
```

在其他机器上可先创建 Python 虚拟环境并安装 numpy 和 manifold3d==4.0.0。audit.cpp 需要 CGAL、GMP、MPFR 开发包。viewer.py 读取 models 和 page.txt 生成 R32.html，使用随包提供的 Three.js r128 与 OrbitControls，许可证见 package/LICENSE。查看器标签数值针对默认参数，调整参数后需同步更新标签。参数文件中的 count 指单侧大型元件数。
