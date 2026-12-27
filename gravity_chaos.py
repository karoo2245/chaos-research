from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def equations(t, state):
    p = state[:6].reshape(3, 2)
    v = state[6:].reshape(3, 2)
    a = np.zeros((3, 2))

    for i in range(3):
        for j in range(3):
            if i != j:
                d = p[j] - p[i]
                a[i] += d / np.linalg.norm(d)**3

    return np.concatenate([v.flatten(), a.flatten()])

initial = np.array([
    -0.97000436, 0.24308753,
    0.97000436, -0.24308753,
    0.0, 0.0,
    0.466203685, 0.43236573,
    0.466203685, 0.43236573,
    -0.93240737, -0.86473146
])

modified = initial.copy()
modified[0] += 0.0001

t = np.linspace(0, 100, 4000)

def simulate(state):
    sol = solve_ivp(
        equations, [0, 100], state,
        t_eval=t, rtol=1e-10, atol=1e-12
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:6].T.reshape(-1, 3, 2)

A = simulate(initial)
B = simulate(modified)

difference = np.linalg.norm(
    (A-B).reshape(len(t), 6), axis=1
)

plt.style.use("dark_background")
plt.figure(figsize=(12, 6))

plt.semilogy(
    t, np.maximum(difference, 1e-16),
    color="cyan"
)

plt.title("Three-Body Sensitivity to Initial Conditions")
plt.xlabel("Time (normalized units)")
plt.ylabel("Trajectory separation")
plt.grid(alpha=0.15)
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "gravity_chaos.png", dpi=200)

print("Initial separation:", difference[0])
print("Final separation:", difference[-1])
print("Maximum separation:", max(difference))

plt.show()
