"""Use a local JSON file to define a PDE. Run this from the extracted folder."""
import sys
from pathlib import Path
import pinnsolve as ps

if not hasattr(ps,"check_installation") or getattr(ps,"__version__",None)!="0.2.0rc3":
    raise SystemExit("Run install_here.py with this Python first.")
ps.check_installation()
problem=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("my_problem.json")
model=ps.solve(problem)
print("Saved model:",model.directory)
print("CSV:",model.predictions)
print("Internal criteria met:",model.converged)
print("Report:",model.directory/"report.json")
if not model.converged:
    print("Review the report before using these results. Independent validation is required.")
