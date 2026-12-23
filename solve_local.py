"""Run a local JSON problem with PINOsolve 0.3.0a2."""
import argparse
from pathlib import Path
import pinosolve as ps

parser = argparse.ArgumentParser()
parser.add_argument("problem", nargs="?", default=Path(__file__).with_name("my_problem.json"))
parser.add_argument("--device", default="cpu", choices=["cpu","cuda"])
parser.add_argument("--output", type=Path)
args = parser.parse_args()
model = ps.solve(args.problem, output=args.output, device=args.device)
print(model.converged, model.predictions, model.report_path)
