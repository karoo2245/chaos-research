"""Reconstructed from the experiment code supplied in the conversation.
Each starting state is reused at four perturbation sizes.
-1 is a censored first-crossing time, not a zero horizon.
"""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import csv

N = 10000
STEPS = 100
THRESHOLD = 0.1
deltas = [1e-3, 1e-6, 1e-9, 1e-12]

def run():
    initial = np.random.default_rng(42).uniform(0, 0.999, N)
    all_horizons, rows = [], []
    out = Path(__file__).resolve().parent / "results" / "reproduced"
    out.mkdir(parents=True, exist_ok=True)
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(12, 6))
    for delta in deltas:
        a, b = initial.copy(), initial + delta
        horizons = np.full(N, -1, dtype=int)
        for step in range(STEPS + 1):
            crossed = (np.abs(a-b) >= THRESHOLD) & (horizons == -1)
            horizons[crossed] = step
            a = 4*a*(1-a)
            b = 4*b*(1-b)
        observed = horizons[horizons >= 0]
        all_horizons.append(horizons)
        row = [delta, len(observed), N, np.mean(observed), np.median(observed), np.percentile(observed, 5), np.percentile(observed, 95)]
        rows.append(row)
        print(f"Error {delta:.0e}: crossed {len(observed)}/{N}, mean={row[3]:.2f}, median={row[4]:.2f}, p5={row[5]:.2f}, p95={row[6]:.2f}")
        probability = [np.mean((horizons >= 0) & (horizons <= t)) for t in range(STEPS+1)]
        ax.plot(range(STEPS+1), probability, label=f"Initial error: {delta:.0e}", linewidth=2)
    ax.set(title="Probability of First Threshold Crossing", xlabel="Iteration", ylabel="Fraction of sampled pairs")
    ax.set_xlim(0, 55)
    ax.legend()
    ax.grid(alpha=.18)
    fig.tight_layout()
    fig.savefig(out/"ensemble.png",dpi=180)
    np.savetxt(out/"ensemble.csv",np.column_stack([initial]+all_horizons),delimiter=",",header="initial_state,horizon_1e-3,horizon_1e-6,horizon_1e-9,horizon_1e-12",comments="",fmt=["%.17g","%d","%d","%d","%d"])
    with (out/"ensemble_summary.csv").open("w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["initial_error","crossed","sample_size","mean","median","p5","p95"])
        writer.writerows(rows)
    plt.close(fig)
    return rows

if __name__ == "__main__":
    run()
