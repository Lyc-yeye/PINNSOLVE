"""非稳态 Couette 流。直接运行本文件，或复制 problem 字典后自行修改。"""
import math
import pinnsolve as ps

problem = {
    "name": "couette_invite_transient",
    "variables": ["y", "t"],
    "unknowns": ["u"],
    "domain": {"y": [0, 1], "t": [0, 0.8]},
    "equations": ["D(u,t)=0.073*D(u,y,2)"],
    "conditions": [
        {"on": {"t": 0},
         "equation": "u=0.15+0.78*y+0.24*sin(pi*y)-0.09*sin(2*pi*y)"},
        {"on": {"y": 0}, "equation": "u=0.15"},
        {"on": {"y": 1}, "equation": "u=0.93"},
    ],
    "query_grid": [23, 17],
}

if __name__ == "__main__":
    model = ps.solve(problem)
    print("模型目录", model.directory)
    print("预测数据", model.predictions)
    print("内部判据", model.converged, "报告", model.directory / "report.json")
    if not model.converged:
        print("内部判据未通过，请检查报告。以下结果只用于诊断。")

    points = [[0.50, 0.20], [0.25, 0.40]]
    values = model.predict(points)
    # 只在求解后核对原题。改动输入后请同步修改核对公式，或移除此段。
    for (y, t), (u,) in zip(points, values):
        a = 0.073 * math.pi**2 * t
        ref = (0.15 + 0.78*y + 0.24*math.sin(math.pi*y)*math.exp(-a)
               - 0.09*math.sin(2*math.pi*y)*math.exp(-4*a))
        print(f"y={y:g}, t={t:g}  u={u:.12g}  解析值={ref:.12g}  绝对误差={abs(u-ref):.3e}")
