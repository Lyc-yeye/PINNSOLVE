"""静态极小面。直接运行本文件，或复制 problem 字典后自行修改。"""
import math
import pinnsolve as ps

problem = {
    "name": "minimal_patch_invite",
    "variables": ["x", "y"],
    "unknowns": ["z"],
    "domain": {"x": [-0.55, 0.45], "y": [-0.4, 0.6]},
    "parameters": {},
    "equations": [
        "z*((1+D(z,y)**2)*D(z,x,2)+(1+D(z,x)**2)*D(z,y,2)"
        "-2*D(z,x)*D(z,y)*D(D(z,x),y))+2*(1+D(z,x)**2+D(z,y)**2)=0"
    ],
    "conditions": [
        {"on": {"x": -0.55}, "equation": "z=sqrt(2-(y-0.1)**2)"},
        {"on": {"x": 0.45}, "equation": "z=sqrt(2-(y-0.1)**2)"},
        {"on": {"y": -0.4}, "equation": "z=sqrt(2-(x+0.05)**2)"},
        {"on": {"y": 0.6}, "equation": "z=sqrt(2-(x+0.05)**2)"},
    ],
    "query_grid": [37, 39],
}

if __name__ == "__main__":
    model = ps.solve(problem)
    print("模型目录", model.directory)
    print("预测数据", model.predictions)
    print("内部判据", model.converged, "报告", model.directory / "report.json")
    if not model.converged:
        print("内部判据未通过，请检查报告。以下结果只用于诊断。")

    points = [[-0.05, 0.10], [0.20, 0.35]]
    values = model.predict(points)
    # 只在求解后核对原题。修改方程、区域或边界后请另选独立参考。
    for (x, y), (z,) in zip(points, values):
        ref = math.sqrt(2.25 - (x + 0.05)**2 - (y - 0.10)**2)
        print(f"x={x:g}, y={y:g}  z={z:.12g}  解析值={ref:.12g}  绝对误差={abs(z-ref):.3e}")
