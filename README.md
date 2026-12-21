# R32 · 三维管式聚合反应器复现

[总结 PDF](windows/R32_summary.pdf) · [Word](windows/R32_summary.docx) · [算例对照表 CSV](windows/R32_table.csv) · [原始工程与场数据](https://github.com/hanshihao2004/R32-Reproduction/releases/tag/archive-v1)

本项目依据 [R32 原论文](https://doi.org/10.1007/s41981-021-00154-5) 重建带 SMX 静态混合器的管式反应器，比较空管和 SMX 的停留时间分布（RTD），再以实验 5 为基准计算丙烯酸正丁酯自由基聚合。几何依据公开尺寸重建。未取得作者 CAD 和完整求解工程。

**复现结论**　POLY07-A 的出口转化率较论文模拟低 2.354 个百分点，数均和重均分子量仍偏低。POLY13-A 按论文表 1 和无聚合热能量方程计算，出口转化率低 39.645 个百分点。两组之间同时改变了动力学和热模型，差异不能单独归因于聚合放热。现有计算未同时复现论文的转化率和分子量。

| 算例 | 主要条件 | X (%) | ΔX (百分点) | Mn (g/mol) | Mw (g/mol) | Đ |
|---|---|---:|---:|---:|---:|---:|
| R32 | 实验 5 对应的论文模拟 | 49.960 | 0 | ≈93,000 | ≈216,000 | ≈2.34 |
| [07-A](windows/POLY07A/) | 修正动力学、放热、共轭传热、式（49） | 47.606 | −2.354 | 69,129 | 172,179 | 2.491 |
| [10-D](windows/POLY10D/) | 07-A 加入凝胶效应假设 | 64.020 | +14.060 | 54,206 | 162,131 | 2.991 |
| [11-B](windows/POLY11/) | 07-A 加入 Mw 和 Đ 对黏度的反馈 | 47.591 | −2.369 | 69,168 | 172,222 | 2.490 |
| [13-A](windows/POLY13/) | 表 1 参数，无聚合热，PP 使用式（56） | 10.315 | −39.645 | 65,683 | 144,050 | 2.193 |
| [13-B](windows/POLY13/method.md) | 13-A 的 PP 导热系数改为 0.22 W/(m·K) | 8.369 | −41.591 | 67,954 | 153,014 | 2.252 |

ΔX 为本项目计算值减去论文模拟值。论文分子量和 Đ 来自图 9 近似读数。实验 5 的实测转化率分别为微波重量法 48.12% 和 NMR 41.90%。[工况、物性公式及离散差异](windows/POLY13/method.md)

## 计算顺序

| 阶段 | 工作内容和数据入口 |
|---|---|
| 三维模型 | [初版](windows/README.md) · [V2 网格前几何优化](windows/V2/) · [几何代码](wsl/V2/) |
| 流场和示踪剂 | [RTD01](windows/RTD01/) · [RTD02 网格与性能](windows/RTD02/) · [RTD03 重力和浓度密度耦合](windows/RTD03/) · [论文曲线对照](windows/RTD03/comparison/) |
| 固定流场 | [01 简化动力学](windows/POLY01/) · [02 链矩](windows/POLY02/) · [03 动力学核查](windows/POLY03_audit/) · [04 温度与参数筛选](windows/POLY04_screen/) |
| 热与流动 | [05 非等温](windows/POLY05/) · [06 四组对照](windows/POLY06/) · [07-A 固液共轭传热](windows/POLY07A/) |
| 分子量 | [08 参数敏感度](windows/POLY08/) · [链转移和终止审查](windows/POLY08/audit/) · [09 IPA 温度依赖](windows/POLY09/) |
| 耦合假设 | [10-D 凝胶](windows/POLY10D/) · [11 分子量反馈](windows/POLY11/) · [12 局部温度诊断](windows/POLY12/screen.csv) · [13 论文条件对照](windows/POLY13/) |

![空管与 SMX 的出口阶跃响应](windows/RTD03/comparison/comparison.png)

在 0–900 s 窗口内，RTD03 对两次实验的平均 RMSE 在空管中从 0.310 降至 0.210，在 SMX 中从 0.176 降至 0.107。两者与论文含重力 CFD 曲线的偏差却均增大，SMX 前沿仍过早。详见[误差表](windows/RTD03/comparison/errors.csv)。

## 恢复完整工程

Git 主分支便于浏览，包含 [WSL 源码及算例配置](wsl/)、[Windows 报告和图表](windows/) 与 [报告生成脚本](reports/)。各阶段说明中的压缩包、STL、原始网格、日志、场和可执行文件等保存在私有发布附件中。历史脚本有本机路径，运行前请检查输入与输出位置。虚拟环境、测试浏览器配置及 Python 缓存不在归档范围内。

在 Linux 或 WSL 的新工作目录运行以下命令。需要已登录且可访问此仓库的 GitHub CLI 和 Python 3.12 以上版本。完整归档收录 21,320 个文件及链接，展开约 24.87 GB，151 个分卷合计 19.06 GB。建议预留 50 GB。下载中断后可重跑，已存在的分卷会核验 SHA-256。恢复工具拒绝覆盖同名目标目录。

~~~bash
gh repo clone hanshihao2004/R32-Reproduction
cd R32-Reproduction
python3 restore.py --download
~~~

只看交付结果可用 `python3 restore.py --download windows`。只校验已下载分卷可用 `python3 restore.py --check`。手动下载时将所有分卷放到 assets 目录，运行 `python3 restore.py`。各组按三位序号拼接后组成独立的 tar.gz 文件。工具按序读取，无需额外拼接空间。

- `restored/wsl` 对应原 WSL 的 Polymer-ReactorLab，保留算例间相对路径和符号链接。
- `restored/windows` 对应 Windows 交付目录 Polymer-ReactorLab。离线查看模型请打开 V2 下的 R32_V2.html。
- `restored/reports` 存放报告生成脚本。既有报告可直接阅读。
- [分卷清单](volumes.json) 按组记录文件名、字节数和 SHA-256。文件清单 [WSL](wsl.json)、[Windows](windows.json)、[报告脚本](reports.json) 记录相对路径、字节数、内容 SHA-256 和链接目标。

## 复算 POLY13

原计算采用 WSL Ubuntu、OpenFOAM v2606、MPI、Python 3 和 NumPy。按 [POLY13 说明](windows/POLY13/README.md) 配置环境后，在仓库根目录执行下列命令。请用新的空目录，保留归档原始结果。

~~~bash
mkdir replay13 && tar -xzf restored/windows/POLY13/replay.tar.gz -C replay13 && (cd replay13 && bash runBoth.sh)
~~~

脚本使用 8 个 MPI 进程。A 从 POLY07-A 的收敛场接续，B 从 A 的末态接续。稳态目录编号表示迭代序号，不能当作物理时间。归档校验只验证文件完整性。

