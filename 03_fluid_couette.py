import pinosolve as ps

q = ps.example("couette")
model = ps.solve(q, report=True, animation=True)
print(model.converged, model.directory, model.report_path)
