from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(2.5, 4.0, 2000)
x = np.full_like(r, 0.251)
states = []

for i in range(800):
    x = r * x * (1 - x)
    if i >= 700:
        states.append(x.copy())

plt.style.use("dark_background")
plt.figure(figsize=(12, 7))

plt.scatter(
    np.tile(r, len(states)),
    np.array(states).flatten(),
    s=0.1,
    color="cyan",
    alpha=0.3
)

plt.title("The Emergence of Chaos")
plt.xlabel("Control parameter r")
plt.ylabel("Long-term system states")
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "bifurcation.png", dpi=150)
plt.show()
