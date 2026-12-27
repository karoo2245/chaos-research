import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from matplotlib.animation import FuncAnimation

G = 1.0
masses = np.ones(3)

def equations(t, state):
    positions = state[:6].reshape(3, 2)
    velocities = state[6:].reshape(3, 2)
    accelerations = np.zeros((3, 2))

    for i in range(3):
        for j in range(3):
            if i != j:
                d = positions[j] - positions[i]
                r = np.linalg.norm(d)
                accelerations[i] += (
                    G * masses[j] * d / r**3
                )

    return np.concatenate([
        velocities.flatten(),
        accelerations.flatten()
    ])

positions = np.array([
    [-0.97000436, 0.24308753],
    [0.97000436, -0.24308753],
    [0.0, 0.0]
])

velocities = np.array([
    [0.466203685, 0.43236573],
    [0.466203685, 0.43236573],
    [-0.93240737, -0.86473146]
])

initial = np.concatenate([
    positions.flatten(),
    velocities.flatten()
])

t = np.linspace(0, 20, 1000)

sol = solve_ivp(
    equations, [0, 20], initial,
    t_eval=t, rtol=1e-10, atol=1e-12
)

if not sol.success:
    raise RuntimeError(sol.message)
paths = sol.y[:6].T.reshape(-1, 3, 2)

plt.style.use("dark_background")
fig, ax = plt.subplots(figsize=(10, 7))

ax.set_xlim(-1.6, 1.6)
ax.set_ylim(-1.2, 1.2)
ax.set_aspect("equal")
ax.set_title("The Three-Body Problem")
ax.grid(alpha=0.1)

colors = ["cyan", "orange", "magenta"]

stars = [
    ax.plot([], [], "o", color=c, markersize=12)[0]
    for c in colors
]

trails = [
    ax.plot([], [], color=c, alpha=0.6)[0]
    for c in colors
]

def update(frame):
    for i in range(3):
        x, y = paths[frame, i]
        stars[i].set_data([x], [y])

        start = max(0, frame - 350)
        trails[i].set_data(
            paths[start:frame+1, i, 0],
            paths[start:frame+1, i, 1]
        )

    return stars + trails

animation = FuncAnimation(
    fig, update,
    frames=len(t),
    interval=20,
    blit=True
)

plt.show()
