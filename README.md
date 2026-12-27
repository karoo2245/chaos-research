# The Limits of Predictability

**Karolina Baćmaga · Independent educational project · December 2026**

A computational investigation of how uncertainty in initial conditions affects prediction in deterministic nonlinear systems. The project connects numerical physics and dynamical systems to the philosophical distinction between determinism and predictability.

[Read the full report (PDF, v2)](docs/The_Limits_of_Predictability_v2.pdf) · [Interactive laboratory (HTML)](docs/index.html)

## Main findings

- For the logistic map at r = 4, the numerical Lyapunov exponent in the original experiment was 0.692535, close to the exact value ln(2) = 0.693147.
- In the ensemble at r = 4, 10,000 sampled initial states were reused across four errors. The median first threshold-crossing time increased from 7 to 37 iterations as the error decreased from 10^-3 to 10^-12.
- The parameter sweep used 5,000 initial states at seven values of r and four errors. All sampled pairs crossed a difference of 0.1 by 300 iterations in the four sampled positive-exponent regimes; none crossed in the three sampled negative-exponent regimes. This includes the periodic window at r = 3.83.
- Across the 16 positive-exponent groups in the sweep, the mean absolute difference between the observed median and the exponential-growth estimate was about 1.21 iterations.
- The double-pendulum energy error decreased from about 0.588 J to 6.52e-10 J as the numerical tolerance was tightened from 10^-4 to 10^-12.

The two statistical experiments represent **180,000 paired cases** (40,000 + 140,000), not 180,000 independent initial states or real physical experiments. The result is a reproduction and exploration of established phenomena, not a new scientific discovery.

## Reproduce the experiments

In Terminal, enter the extracted project directory.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
python -m unittest discover -s tests -v
```

The default dependency file uses the original project's main library versions. For the verified v2 environment, use Python 3.12 and install `requirements-audit.txt` instead (NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8; audit executed on Python 3.12.16). The complete original dependency list is preserved as `requirements-original.txt` for provenance. Exact floating-point results can vary across environments.

Run any script individually to inspect its plots or animations, e.g. `python pendulum.py`. The batch runner uses a headless plot backend and writes re-run plots separately.

| Script | Purpose |
| --- | --- |
| chaos.py | Two nearby logistic-map trajectories |
| bifurcation.py | Bifurcation diagram |
| pendulum.py | Double-pendulum animation |
| energy.py | Double-pendulum energy conservation |
| experiment.py | Initial-condition perturbation |
| lyapunov.py | Numerical Lyapunov exponent |
| prediction.py | Observed and estimated horizon |
| three_body.py | Figure-eight orbit animation |
| gravity_chaos.py | Three-body trajectory separation |
| convergence.py | Solver tolerance and energy error |
| ensemble.py | First-crossing distributions at r = 4 |
| parameter_sweep.py | Crossing fractions and horizon estimates at seven r values |

## Data and provenance

- `results/measurements.csv` and the images immediately inside `results/`: original project outputs, retained unchanged.
- `results/reported_statistical.csv`: values transcribed from the author's terminal outputs in the working conversation.
- `results/reproduced/`: reconstructed statistical experiment source outputs and re-run plots; `v1/` contains re-run original plots. The ensemble CSV contains a row per sampled state, reused across four perturbations. A horizon of -1 indicates no crossing by the observation cutoff.
- The last two scripts were reconstructed from the conversation and the reported data rather than recovered from the original ZIP. Re-running reproduces the reported crossing counts and medians, and the reported ensemble statistics at their stated precision. Small differences in estimated Lyapunov exponents (up to approximately 0.00004) and predicted horizons remain; the report explicitly separates original and re-run values.
- The original duplicate file with an accidental command in its filename has been omitted. The original integrators now check for successful completion. The original model equations and input parameters have been preserved.

## Interactive laboratory

Open `docs/index.html` directly in a modern browser. It works offline, has no external dependencies or trackers, and contains four live demonstrations. The browser does its own computations, including a smaller seeded ensemble and fixed-step RK4 animations; these are illustrative, not the original research data. The report uses Python and adaptive ODE integration where applicable.

The `docs/` folder is prepared for static hosting via GitHub Pages. To publish, create a repository, upload the project, and select the main branch and `/docs` as the Pages source, if your repository and account plan support it. Review the report and your author name first. No remote repository has been created and no public release has been made by packaging this archive.

## Limitations and AI disclosure

A finite sample and horizon cannot establish universal predictability or chaos. The approximate exponential horizon is not a guaranteed bound or an exact prediction for each starting state. Crossing the selected error threshold need not be irreversible. The special three-body orbit's separation may reflect phase drift rather than chaotic instability. These simulations do not resolve questions about free will, quantum mechanics, or whether the universe is deterministic.

Generative AI assisted with code development, debugging, mathematical explanations, documentation, reconstruction, numerical auditing and the interactive laboratory. The author executed the original experiments locally and supplied their output. The v2 package was checked in a separate environment. This is an independent learning project, not peer-reviewed research.
