"""CPU end-to-end check for an installed public wheel."""
import sys
import math
import tempfile
from pathlib import Path

if __name__ == "__main__":
    import torch
    import pinosolve as ps
    torch.set_num_threads(1)
    print(sys.version,ps.check_installation(deep=True),flush=True)
    assert len(ps.cases())==34
    with tempfile.TemporaryDirectory() as temp:
        p=Path(temp)/"heat"
        q=ps.example("heat")
        q["parameters"]["k"]=.12
        s=ps.solve(q,device="cpu",output=p,report=True,animation=True)
        assert s.report_path.is_file() and s.predictions.is_file() and list(p.rglob("*.gif"))
        m=ps.load(p)
        value=float(m.predict([[0.5,0.2]])[0][0])
        exact=math.exp(-.12*math.pi**2*.2)
        print("converged",s.converged,"held-out",value,"absolute error",abs(value-exact),flush=True)
        assert s.converged and abs(value-exact)<.005
        print("PASS",flush=True)
