from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

g = 9.81
L = 1.0

def equations(t, state):
    a, b, wa, wb = state
    d = a - b
    den = 3 - np.cos(2*d)

    aa = (
        -3*g*np.sin(a)
        - g*np.sin(a-2*b)
        - 2*np.sin(d)*L*(
            wb**2 + wa**2*np.cos(d)
        )
    ) / (L*den)

    ab = (
        2*np.sin(d)*(
            2*L*wa**2
            + 2*g*np.cos(a)
            + L*wb**2*np.cos(d)
        )
    ) / (L*den)

    return [wa, wb, aa, ab]

tolerances = [1e-4, 1e-6, 1e-8, 1e-10, 1e-12]
errors = []

for tol in tolerances:
    sol = solve_ivp(
        equations,
        [0, 40],
        [2.1, 1.3, 0, 0],
        t_eval=np.linspace(0, 40, 2000),
        rtol=tol,
        atol=tol/100
    )

    if not sol.success:
        raise RuntimeError(sol.message)

    a, b, wa, wb = sol.y

    K = L**2 * (
        wa**2 + 0.5*wb**2
        + wa*wb*np.cos(a-b)
    )

    U = -g*L*(2*np.cos(a)+np.cos(b))
    E = K + U

    error = np.max(np.abs(E-E[0]))
    errors.append(error)

    print(
        f"Tolerance: {tol:.0e} | "
        f"Energy error: {error:.6e} J"
    )

plt.style.use("dark_background")
plt.figure(figsize=(10, 6))
plt.loglog(tolerances, errors, "o-", color="cyan")
plt.xlabel("Numerical tolerance")
plt.ylabel("Maximum energy error (J)")
plt.title("Numerical Convergence Analysis")
plt.grid(alpha=0.2)
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "convergence.png", dpi=200)
plt.show()
