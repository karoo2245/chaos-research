import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from matplotlib.animation import FuncAnimation

g = 9.81
L = 1.0

def equations(t, state):
    a, b, wa, wb = state
    d = a - b
    den = 3 - np.cos(2*d)

    aa = (
        -3*g*np.sin(a)
        - g*np.sin(a-2*b)
        - 2*np.sin(d)*L*(wb**2 + wa**2*np.cos(d))
    ) / (L*den)

    ab = (
        2*np.sin(d)*(
            2*L*wa**2
            + 2*g*np.cos(a)
            + L*wb**2*np.cos(d)
        )
    ) / (L*den)

    return [wa, wb, aa, ab]

t = np.linspace(0, 40, 2000)

def simulate(initial):
    sol = solve_ivp(
        equations, [0, 40], initial,
        t_eval=t, rtol=1e-10, atol=1e-12
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    a, b = sol.y[:2]

    x1 = L*np.sin(a)
    y1 = -L*np.cos(a)
    x2 = x1 + L*np.sin(b)
    y2 = y1 - L*np.cos(b)

    return x1, y1, x2, y2

A = simulate([2.1, 1.3, 0, 0])
B = simulate([2.1001, 1.3, 0, 0])

plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(8, 8))

ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.2, 2.2)
ax.set_aspect("equal")
ax.set_title("Deterministic Chaos: Double Pendulum")
ax.grid(alpha=0.1)

lineA, = ax.plot([], [], "o-", color="cyan")
lineB, = ax.plot([], [], "o-", color="orange")
trailA, = ax.plot([], [], color="cyan", alpha=0.3)
trailB, = ax.plot([], [], color="orange", alpha=0.3)
clock = ax.text(0.03, 0.95, "", transform=ax.transAxes)

def update(i):
    for S, line, trail in [
        (A, lineA, trailA),
        (B, lineB, trailB)
    ]:
        x1, y1, x2, y2 = S
        line.set_data(
            [0, x1[i], x2[i]],
            [0, y1[i], y2[i]]
        )
        start = max(0, i-200)
        trail.set_data(
            x2[start:i+1],
            y2[start:i+1]
        )

    clock.set_text(f"Time: {t[i]:.2f} s")
    return lineA, lineB, trailA, trailB, clock

animation = FuncAnimation(
    fig, update, frames=len(t),
    interval=20, blit=True, repeat=True
)

plt.show()
