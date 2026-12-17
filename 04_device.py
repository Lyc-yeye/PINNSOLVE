"""Select the fitting device. The independent prediction check uses CPU by default."""
import argparse
from pathlib import Path
from time import perf_counter
import pinnsolve as ps

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--case", choices=["couette", "lid"], default="couette")
    cli.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    cli.add_argument("--output", type=Path)
    args = cli.parse_args()
    problem = ps.example(args.case)
    start = perf_counter()
    model = ps.solve(problem, device=args.device, output=args.output)
    elapsed = perf_counter() - start
    print("case", args.case, "device", args.device, "solve seconds", round(elapsed, 4))
    print("model", model.directory, "converged", model.converged)
    if args.device == "cuda":
        print("CUDA operations", model.directory / "cuda_fit.json")
    point = [0.5, 0.2] if args.case == "couette" else [0.5, 0.5]
    value = model.predict([point])[0]
    print("point", point, "fields", dict(zip(problem["unknowns"], value)))
    if args.case == "couette":
        print("absolute error vs rounded reference", abs(value[0] - 0.74779306))
    if not model.converged:
        raise SystemExit("Review report.json before using the results.")

if __name__ == "__main__":
    main()
