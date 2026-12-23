# PINOsolve 0.3.0a2

**Windows · macOS · Linux · CPython 3.11+ · Alpha**

[项目主页](https://lyc-yeye.github.io/pinnsolve/) · [34 个算例](https://lyc-yeye.github.io/pinnsolve/gallery.html) · [下载与安装](https://lyc-yeye.github.io/pinnsolve/install.html) · [English](https://lyc-yeye.github.io/pinnsolve/en.html) · [Release notes](CHANGELOG.md)

在本地输入微分方程、定义域和初边值，使用自动微分与物理损失拟合神经网络。支持场值查询、模型回读、CSV、HTML 报告和 GIF。每次求解在本机优化，不包含预训练权重或传统 PDE 求解器。网络的内部残差检查不能代替独立误差验证。

## 安装

下载完整仓库并解压。在标准 64 位 CPython 虚拟环境中，进入仓库目录运行以下命令。安装程序自动选择与当前解释器匹配的本地 wheel 并核对 SHA-256。也可单独下载安装包，按照[安装页](https://lyc-yeye.github.io/pinnsolve/install.html)中的平台命令安装。

| 下载安装包 | CPython |
| --- | --- |
| [Windows x64](downloads/pinosolve-0.3.0a2-cp311-abi3-win_amd64.whl) | 3.11+ |
| [macOS · Apple Silicon](downloads/pinosolve-0.3.0a2-cp311-abi3-macosx_11_0_arm64.whl) | 3.11+ |
| [Linux x86-64](downloads/pinosolve-0.3.0a2-cp311-abi3-manylinux_2_17_x86_64.whl) | 3.11+ |

需有与系统和解释器匹配的 PyTorch、NumPy、Matplotlib 和 Pillow。Linux 需 glibc，Mac 需 macOS 11 或更高，依赖包可能要求更新系统。Apple 芯片请使用原生 arm64 Python。Mac 使用 CPU 求解，暂不支持 MPS。暂不支持自由线程版 Python。[校验和](downloads/SHA256SUMS.txt) · [绘图示例](downloads/PINOsolve-34.zip)

```shell
python install_here.py
python -c "import pinosolve as ps; print(ps.check_installation())"
```

运行 `python check_solver.py` 可用 CPU 求解一道热传导问题，测试报告、动图与模型回读。建议先在新环境验证，再卸载 0.3.0a1。旧模型目录不能直接载入，导入名已改为 `pinosolve`。

## 输入方程与求解

```python
import pinosolve as ps

q = ps.example("heat")
q["parameters"]["k"] = 0.12
print(ps.diagnose(q))
m = ps.solve(q, report=True, animation=True)
print(m.directory, m.converged, m.report_path)
print(ps.load(m.directory).predict([[0.5, 0.2]]))
```

可直接编辑 [JSON 题面](examples/heat.json)，使用 `python -m pinosolve examples/heat.json`。若缺少条件，部分标量问题可识别自由参数或构造带明确假设的候选解族。缺失任意函数时，有限个样例不穷尽全部解。

## 验证范围

| 系统 | 已完成的 CPU 验证 |
| --- | --- |
| Windows x64 · CPython 3.11 | 七项求解、模型回读、报告和动图开关 |
| Windows x64 · CPython 3.12、3.13、3.14、3.15 | 各完成一次热传导求解、回读、报告和动图 |
| Ubuntu x86-64 · WSL · CPython 3.12 | 七项求解、模型回读、报告和动图开关 |
| macOS 14.4 · Apple M3 Pro · CPython 3.13 | 热传导求解、231 点独立后验、回读、报告和动图 |

七项测试包括热传导、Couette 流、极小面、自定义二阶方程和三种缺条件情形。算例馆有 34 个编号，包括题面、解析参考和单题记录。29 与 44 共用同一题面。未验证全部 34 题的通用精度。G01 和 G02 为地球物理预告。

## English

Run `python install_here.py` in a fresh virtual environment with standard 64-bit CPython 3.11+ and compatible PyTorch wheels. The macOS build targets Apple Silicon and uses CPU. Linux requires glibc. Run `python check_solver.py` to fit a neural field on CPU and check reports, animations and model loading. For some incomplete problems the solver can display parameterized families or sampled completions. A residual check does not establish uniqueness or accuracy. The gallery includes input illustrations, analytic references and recorded single-case results. Generalization across all 34 entries remains unverified.

Windows x64 passed a heat-equation check on CPython 3.11–3.15. Seven CPU tests passed on Windows with CPython 3.11 and Ubuntu x86-64 under WSL with Python 3.12. The M3 Pro passed the heat check on macOS 14.4 with Python 3.13. CUDA was tested on Windows with an RTX 3060 Laptop GPU.

© 2026 PINOsolve. [License](LICENSE.txt)
