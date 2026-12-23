"""Display available PINOsolve devices without starting training."""
import pinosolve as ps

info = ps.check_installation(deep=True)
print(info)
print("Supported solver devices:", ["cpu", "cuda"] if info["cuda"] else ["cpu"])
