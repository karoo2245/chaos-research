from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

initial_errors = [1e-3, 1e-6, 1e-9, 1e-12]
threshold = 0.1

plt.style.use("dark_background")
plt.figure(figsize=(12, 6))

for delta in initial_errors:
    a = 0.251
    b = a + delta
    errors = []

    for i in range(100):
        errors.append(abs(a - b))
        a = 4*a*(1-a)
        b = 4*b*(1-b)

    crossing = next(
        (i for i, e in enumerate(errors)
         if e >= threshold),
        None
    )

    predicted = np.log(threshold/delta)/np.log(2)

    print(
        f"Initial error: {delta:.0e} | "
        f"Observed: {crossing} | "
        f"Predicted: {predicted:.2f}"
    )

    plt.semilogy(
        np.maximum(errors, 1e-16),
        label=f"Initial error: {delta:.0e}"
    )

plt.axhline(threshold, color="red", linestyle="--")
plt.xlabel("Iteration")
plt.ylabel("Prediction error")
plt.title("The Horizon of Predictability")
plt.legend()
plt.grid(alpha=0.15)
plt.tight_layout()
output_dir = Path(__file__).resolve().parent / "results" / "reproduced" / "v1"
output_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(output_dir / "prediction.png", dpi=200)
plt.show()
