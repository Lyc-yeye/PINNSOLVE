# PINNSOLVE 0.2.0rc3

面向理论物理与流体力学的本地 Python 求解库。Windows x64 提供独立运行时。macOS 两种架构待测试，Linux x64 已验证安装和导入，数值求解待测试。

[项目主页](https://lyc-yeye.github.io/pinnsolve/) · [算例馆](https://lyc-yeye.github.io/pinnsolve/gallery.html) · [三维剖切](https://lyc-yeye.github.io/pinnsolve/flow.html) · [涡流和方腔](https://lyc-yeye.github.io/pinnsolve/vortices.html) · [激波反射](https://lyc-yeye.github.io/pinnsolve/mach.html) · [English](https://lyc-yeye.github.io/pinnsolve/en.html) · [中文指南](https://lyc-yeye.github.io/pinnsolve/downloads/guide.pdf)

## macOS 与 Linux 预览版

[下载合并 ZIP](https://lyc-yeye.github.io/pinnsolve/downloads/PINNSOLVE-0.2.0rc3-macOS-Linux-preview.zip) · [校验清单](https://lyc-yeye.github.io/pinnsolve/downloads/SHA256SUMS.txt)

| 平台 | 状态 | 单独下载 |
| --- | --- | --- |
| macOS 11+ · Apple Silicon | **待测试** | [arm64 wheel](https://lyc-yeye.github.io/pinnsolve/downloads/pinnsolve-0.2.0rc3-cp311-abi3-macosx_11_0_arm64.whl) |
| macOS 11+ · Intel | **待测试** | [x86_64 wheel](https://lyc-yeye.github.io/pinnsolve/downloads/pinnsolve-0.2.0rc3-cp311-abi3-macosx_11_0_x86_64.whl) |
| Linux x86_64 · glibc 2.17+ | Ubuntu（WSL）Python 3.12.3 已验证安装和导入，求解待测试 | [x86_64 wheel](https://lyc-yeye.github.io/pinnsolve/downloads/pinnsolve-0.2.0rc3-cp311-abi3-manylinux_2_17_x86_64.whl) |

合并包解压后进入 PINNSOLVE-preview 目录，运行 `python3 install_here.py`。脚本按当前解释器的架构选择 wheel。需要标准 64 位 CPython 3.11+（启用 GIL）和 pip。缺少 NumPy 或 SciPy 时需要联网安装依赖。Mac 尚未真机验证，所有移植版均未完成数值验收。

## Windows x64 快速开始

Windows 版适用于 64 位 Python 3.11+，3.11 至 3.15 已验证安装和核心加载。

[直接下载完整 ZIP（58.7 MB）](https://raw.githubusercontent.com/Lyc-yeye/PINNSOLVE/main/downloads/PINNSOLVE-0.2.0rc3-Windows-x64.zip) · [项目下载目录](downloads/) · [校验清单](SHA256SUMS.txt)

完整 ZIP 已包含离线依赖、说明和三个示例。也可以直接克隆本仓库，根目录的安装脚本和示例可直接使用，无需再次解压 downloads 里的副本。

| 文件 | 说明 |
| --- | --- |
| [01_heat.py](01_heat.py) | 自定义一维热方程，给出初值和边界后查询指定点 |
| [02_theory_rt.py](02_theory_rt.py) | 理论物理，求矩形区域上的静态极小面，核对两点深度 |
| [03_fluid_couette.py](03_fluid_couette.py) | 流体力学，非稳态 Couette 流和解析速度核对 |
| [my_problem.json](my_problem.json) | 自定义 PDE 模板，执行 `python solve_local.py my_problem.json` |
| [demo](demo/) | 保留整个 demo 文件夹，打开 index.html。56 条记录可查询方程、验证方法及文献，可离线回放和导出 CSV |

## Windows 安装选项

[完整安装包](https://lyc-yeye.github.io/pinnsolve/downloads/PINNSOLVE-0.2.0rc3-Windows-x64.zip) 包含离线 wheel、安装脚本、PDF 和三个示例。可通过 [SHA256 清单](https://lyc-yeye.github.io/pinnsolve/downloads/SHA256SUMS.txt) 核对文件。请从本仓库或项目主页下载，避免从其他索引安装同名项目。

完整解压后，在该目录使用平时的 Python 执行以下命令。

```powershell
python install_here.py
python 01_heat.py
```

已有 Python 和 pip 的使用者也可单独下载 [wheel](https://lyc-yeye.github.io/pinnsolve/downloads/pinnsolve-0.2.0rc3-1-py3-none-win_amd64.whl)，然后在其所在目录安装。

```powershell
python -m pip install --no-index --no-deps ./pinnsolve-0.2.0rc3-1-py3-none-win_amd64.whl
```

## 本地使用

```python
import pinnsolve as ps

problem = ps.fm.example("couette")
model = ps.solve(problem)
print(model.converged, model.predictions)
print(model.predict([[0.5, 0.2]]))
```

可用 `ps.tp.example("rt")` 获取理论物理示例。自定义 PDE 请参考指南和包内的 `01_heat.py`。收敛标记只反映内部检查，使用结果前请独立核验。历史算例馆的 56 条记录包含参数变体和多种观测量，部分历史方法未随本版发布。网站只提供下载和结果回放，求解在本机完成。

## 运行环境

当前版本在本地 CPU 上计算，求解子进程不使用 GPU。示例运行后请查看工作目录中的 pinnsolve_runs。安装过程中不需要单独安装 Python 3.11 或改变全局 CUDA 设置。Windows 安装包包含编译后的核心和本地运行时，本仓库不提供训练源码。

## 合作

欢迎材料力学、石油工程、地球物理及其他领域的研究者提供公开基准、方程和可复现的验证方案。联系 [yeye](https://lyc-yeye.github.io/) · [liysh96@mail2.sysu.edu.cn](mailto:liysh96@mail2.sysu.edu.cn)。

© 2026 PINNSOLVE。保留所有权利。允许下载并在本地使用，请勿再分发或转授权。第三方组件保留各自许可。
