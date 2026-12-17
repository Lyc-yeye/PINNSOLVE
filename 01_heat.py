import pinnsolve as ps

problem = {
    "variables": ["y", "t"],
    "unknowns": ["u"],
    "domain": {"y": [0, 1], "t": [0, 0.8]},
    "equations": ["D(u,t)=0.08*D(u,y,2)"],
    "conditions": [
        {"on": {"t": 0}, "equation": "u=sin(pi*y)"},
        {"on": {"y": 0}, "equation": "u=0"},
        {"on": {"y": 1}, "equation": "u=0"},
    ],
    "query_grid": [33, 33],
}
model = ps.solve(problem)
print(model.directory, model.converged)
print(model.predict([[0.5, 0.2]]))
