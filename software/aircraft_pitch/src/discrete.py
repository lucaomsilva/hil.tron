"""Open-loop simulation of the discrete-time aircraft pitch model.

The loop steps the plant one sample at a time (x[k+1] = Ad x[k] + Bd u[k]),
the same way the HIL host will step it between FPGA control updates.
"""

import control as ct
import matplotlib.pyplot as plt
import numpy as np

from plant import (DELTA_STEP, OUTPUT_DIR, SIM_TIME, STATE_NAMES, TS,
                   continuous_model, discrete_model)


def main():
    sys_d = discrete_model()
    Ad, Bd, Cd, Dd = sys_d.A, sys_d.B, sys_d.C, sys_d.D

    np.set_printoptions(precision=6, suppress=False)
    print(f"Discrete model (ZOH, Ts = {TS} s):")
    print(f"Ad =\n{Ad}\nBd =\n{Bd}\nCd = {Cd}\nDd = {Dd}\n")
    print(f"Poles: {np.round(sys_d.poles(), 6)}\n")

    n_steps = int(round(SIM_TIME / TS)) + 1
    t = np.arange(n_steps) * TS
    x = np.zeros((Ad.shape[0], n_steps))
    y = np.zeros(n_steps)

    for k in range(n_steps):
        u_k = DELTA_STEP
        y[k] = (Cd @ x[:, k]).item() + Dd.item() * u_k
        if k + 1 < n_steps:
            x[:, k + 1] = Ad @ x[:, k] + Bd[:, 0] * u_k

    # Compare with the continuous model at the sample instants.
    resp_c = ct.forced_response(continuous_model(), T=t, U=DELTA_STEP * np.ones_like(t),
                                return_x=True)
    max_err = np.max(np.abs(resp_c.states - x))
    print(f"Max |x_continuous - x_discrete| at sample instants: {max_err:.3e}")

    print(f"\nStep delta = {DELTA_STEP} rad, t = {SIM_TIME} s:")
    for name, value in zip(STATE_NAMES, x[:, -1]):
        print(f"  {name:12s} = {value:.6f}")
    print(f"  output theta = {y[-1]:.6f}")

    fig, axes = plt.subplots(len(STATE_NAMES), 1, figsize=(10, 8), sharex=True)
    for i, ax in enumerate(axes):
        ax.step(t, x[i], where="post", linewidth=2)
        ax.set_ylabel(STATE_NAMES[i])
        ax.grid(True)
    axes[0].set_title(
        f"Aircraft pitch - discrete open-loop step (delta = {DELTA_STEP} rad, Ts = {TS} s)")
    axes[-1].set_xlabel("Time [s]")
    fig.tight_layout()

    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / "aircraft_pitch_discrete.png"
    fig.savefig(path)
    print(f"\nPlot saved: {path}")


if __name__ == "__main__":
    main()
