from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(2.5, 4.0, 5000)
x = np.full_like(r, 0.251)
lyapunov = np.zeros_like(r)

# Pomijamy poczatkowe iteracje
for _ in range(1000):
    x = r * x * (1 - x)

# Obliczamy wykladnik Lapunowa
for _ in range(2000):
    derivative = np.abs(r * (1 - 2*x))
    lyapunov += np.log(
        np.maximum(derivative, 1e-300)
    )
    x = r * x * (1 - x)

lyapunov /= 2000

plt.style.use("dark_background")
plt.figure(figsize=(13, 6))

plt.plot(r, lyapunov, color="cyan", linewidth=0.7)

plt.fill_between(
    r, 0, lyapunov,
    where=lyapunov > 0,
    color="orange", alpha=0.4,
    label="Positive exponent"
)

plt.axhline(0, color="white", linestyle="--")
plt.title("Quantifying Chaos: Lyapunov Exponent")
plt.xlabel("Control parameter r")
plt.ylabel("Lyapunov exponent")
plt.ylim(-2, 1)
plt.legend()
plt.grid(alpha=0.15)
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "lyapunov.png", dpi=200)

print("Lyapunov exponent at r=4:", lyapunov[-1])
print("Theoretical value:", np.log(2))

plt.show()
