from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def simulate(x, r=4, steps=50):
    results = [x]

    for _ in range(steps):
        x = r * x * (1 - x)
        results.append(x)

    return np.array(results)

a = simulate(0.25)
b = simulate(0.25001)

plt.style.use("dark_background")
plt.figure(figsize=(12, 6))

plt.plot(a, label="System A", color="cyan")
plt.plot(b, label="System B", color="orange")

plt.title("The Limits of Predictability")
plt.xlabel("Iteration")
plt.ylabel("System state")
plt.legend()
plt.grid(alpha=0.15)
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "chaos.png", dpi=200)
plt.show()
