"""Solve a local PDE from JSON. Pass --device cuda for supported Windows and Linux problems."""
import argparse
from pathlib import Path
import pinnsolve as ps

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", type=Path, nargs="?", default=Path(__file__).with_name("my_problem.json"))
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if getattr(ps, "__version__", None) != "0.3.0a1":
        raise SystemExit("Run install_here.py with this Python first.")
    model = ps.solve(args.problem, device=args.device, output=args.output)
    print("Fitting device", args.device)
    print("Saved model", model.directory)
    print("CSV", model.predictions)
    print("Internal criteria met", model.converged)
    print("Report", model.directory / ("metrics.json" if (model.directory / "metrics.json").exists() else "report.json"))
    if args.device == "cuda":
        print("CUDA operations", model.directory / "cuda_fit.json")
    if not model.converged:
        print("Review the report before using these results. Independent validation is required.")

if __name__ == "__main__":
    main()
