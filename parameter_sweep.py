"""Reconstructed from the reported parameter sweep.
The 1000-step burn-in and ensemble Lyapunov estimate are intentional.
"""
import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path

N=5000
STEPS=300
THRESHOLD=.1
parameters=[3.2,3.5,3.6,3.7,3.83,3.9,4.0]
deltas=[1e-3,1e-6,1e-9,1e-12]

def run():
    initial=np.random.default_rng(42).uniform(.001,.999,N)
    rows=[]
    out=Path(__file__).resolve().parent / "results" / "reproduced"; out.mkdir(parents=True,exist_ok=True)
    for r in parameters:
        x=initial.copy()
        for _ in range(1000):
            x=r*x*(1-x)
        base=x.copy()
        total=0.
        for _ in range(1000):
            derivative=np.abs(r*(1-2*x))
            total+=np.mean(np.log(np.maximum(derivative,1e-300)))
            x=r*x*(1-x)
        lyap=total/1000
        print(f"r={r} | Lyapunov={lyap:.5f}")
        for delta in deltas:
            a=base.copy()
            b=base+np.where(base<=1-delta,delta,-delta)
            horizons=np.full(N,-1,dtype=int)
            for step in range(STEPS+1):
                crossed=(np.abs(a-b)>=THRESHOLD)&(horizons==-1)
                horizons[crossed]=step
                a=r*a*(1-a)
                b=r*b*(1-b)
            observed=horizons[horizons>=0]
            fraction=len(observed)/N
            median=np.sort(observed)[N//2-1] if len(observed)>=N/2 else np.nan
            predicted=np.log(THRESHOLD/delta)/lyap if lyap>0 else np.nan
            rows.append([r,delta,lyap,fraction,median,predicted,len(observed),N])
            print(f"Error {delta:.0e} | Crossed {fraction:.1%} | Median {median} | Predicted {predicted:.2f}")
    with (out/"parameter_sweep.csv").open("w",newline="") as f:
        writer=csv.writer(f);writer.writerow(["r","initial_error","lyapunov","crossed_fraction","median_horizon","predicted_horizon","crossed_count","sample_size"]);writer.writerows(rows)
    d=np.array(rows)
    plt.style.use("dark_background")
    fig,axes=plt.subplots(1,3,figsize=(15,5))
    axes[0].plot(d[::4,0],d[::4,2],"o-",color="cyan")
    axes[0].axhline(0,color="white",linestyle="--",alpha=.7)
    axes[0].set(title="Lyapunov exponent",xlabel="Parameter r",ylabel="Exponent per iteration")
    for delta in deltas:
        s=d[d[:,1]==delta]
        axes[1].plot(s[:,0],s[:,3],"o-",label=f"{delta:.0e}")
        v=s[np.isfinite(s[:,4])&np.isfinite(s[:,5])]
        axes[2].scatter(v[:,5],v[:,4],label=f"{delta:.0e}")
    axes[1].set(title="First crossing by 300",xlabel="Parameter r",ylabel="Observed fraction")
    axes[2].plot([0,145],[0,145],"--",color="white",alpha=.7)
    axes[2].set(title="Estimated vs observed",xlabel="Estimated iterations",ylabel="Observed median iterations",xlim=(0,145),ylim=(0,145))
    axes[1].legend();axes[2].legend()
    for ax in axes: ax.grid(alpha=.15)
    fig.tight_layout();fig.savefig(out/"parameter_sweep.png",dpi=200);plt.close(fig)
    valid=d[np.isfinite(d[:,4])&np.isfinite(d[:,5])]
    print("MAE (finite positive-λ groups):",np.mean(np.abs(valid[:,4]-valid[:,5])))
    return rows

if __name__=="__main__":
    run()
