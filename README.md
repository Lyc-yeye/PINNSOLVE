# PINNSOLVE 0.3.0a1 · Alpha

在本地用 Python 写下方程、计算域和边界条件，求解后查询场值。提供理论物理和流体力学入口。包含 PINN、特征残差、谱方法和针对特定方程的数值实现。

Define and solve supported physics problems locally in Python. The package combines physics-informed models with specialized numerical methods.

[官网 · Website](https://lyc-yeye.github.io/pinnsolve/) · [64 条算例 · Gallery](https://lyc-yeye.github.io/pinnsolve/gallery.html) · [本次新增 8 条 · New in 0.3.0a1](https://lyc-yeye.github.io/pinnsolve/gallery.html?release=0.3.0a1) · [中文手册](https://lyc-yeye.github.io/pinnsolve/downloads/guide.pdf) · [English guide](https://lyc-yeye.github.io/pinnsolve/downloads/guide-en.pdf) · [更新日志 · Changes](CHANGELOG.md)

## 安装 / Install

首次切换到 Alpha 请从完整包运行 install_here.py。使用旧版更新器的用户也请按此方式安装。

To switch to this alpha, run install_here.py from the new kit, including when an earlier updater is already installed.

- [Windows x64](https://lyc-yeye.github.io/pinnsolve/downloads/PINNSOLVE-0.3.0a1-Windows-x64.zip) · 标准 CPython 3.11+，离线安装。Extract and run with the same Python used for your project.
- [Linux x86_64 and macOS](https://lyc-yeye.github.io/pinnsolve/downloads/PINNSOLVE-0.3.0a1-macOS-Linux.zip) · CPython 3.11+ with GIL, glibc 2.17+ or macOS 11+. pip installs NumPy and SciPy if needed. Mac 待真机验证 / hardware checks pending.

完整包解压后在所在目录运行。Linux 和 Mac 可将 python 换为 python3。Use the installer from your platform kit.

```sh
python install_here.py
python 01_heat.py
python solve_local.py examples/new2.json
```

## 使用 / Use

```python
import pinnsolve as ps

q = ps.example("heat")
q["parameters"]["k"] = 0.12
print(ps.prepare(q)["coordinates"])
m = ps.solve(q)
print(m.converged, m.directory)
print(ps.load(m.directory).predict([[0.5, 0.2]]))
```

修改 examples 下的 JSON，或直接传入字典。组合求解使用 CPU。支持的常规路径可通过 device="cuda" 选择 GPU。按需更新需安装 cryptography>=42，运行 python -m pinnsolve.update --apply。正常导入和求解均可离线。

Edit the JSON inputs or pass a dictionary. Composed models run on CPU. Selected standard models support device="cuda". For signed updates install cryptography>=42 and run python -m pinnsolve.update --apply.

## 合作 / Collaboration

材料力学、石油工程、地球物理等方向欢迎来信。We welcome collaboration in mechanics, petroleum engineering, geophysics and other fields.

yeye · liysh96@mail2.sysu.edu.cn · aulivier0326@gmail.com

© 2026 PINNSOLVE. Local use only. All rights reserved. See LICENSE.txt.
