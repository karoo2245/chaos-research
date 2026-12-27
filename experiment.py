from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

def simulate(x, r, steps=50):
    results = [x]
    for _ in range(steps):
        x = r * x * (1 - x)
        results.append(x)
    return np.array(results)

plt.style.use("dark_background")
plt.figure(figsize=(12, 6))

for r in [2.5, 3.2, 3.5, 3.9, 4.0]:
    a = simulate(0.251, r)
    b = simulate(0.25101, r)
    difference = np.abs(a - b)

    plt.semilogy(
        np.maximum(difference, 1e-16),
        label=f"r = {r}"
    )

plt.title("Sensitivity to Initial Conditions")
plt.xlabel("Iteration")
plt.ylabel("Difference between systems")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "experiment.png", dpi=200)
plt.show()
