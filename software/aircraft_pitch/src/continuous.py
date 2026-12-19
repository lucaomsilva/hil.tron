"""Open-loop simulation of the continuous-time aircraft pitch model."""

import control as ct
import matplotlib.pyplot as plt
import numpy as np

from plant import DELTA_STEP, OUTPUT_DIR, SIM_TIME, STATE_NAMES, continuous_model


def main():
    sys_c = continuous_model()
    print(f"Continuous state-space model:\n{sys_c}\n")
    tf_c = ct.ss2tf(sys_c)
    # Remove round-off terms (for example 1e-16 s^2) from the numerator.
    num = np.trim_zeros(np.where(np.abs(tf_c.num[0][0]) < 1e-12, 0.0, tf_c.num[0][0]), "f")
    print(f"Transfer function theta/delta:\n{ct.tf(num, tf_c.den[0][0])}\n")
    print(f"Poles: {np.round(sys_c.poles(), 4)}\n")

    t = np.linspace(0.0, SIM_TIME, 2001)
    u = DELTA_STEP * np.ones_like(t)
    resp = ct.forced_response(sys_c, T=t, U=u, return_x=True)
    x = resp.states

    print(f"Step delta = {DELTA_STEP} rad, t = {SIM_TIME} s:")
    for name, value in zip(STATE_NAMES, x[:, -1]):
        print(f"  {name:12s} = {value:.6f}")

    fig, axes = plt.subplots(len(STATE_NAMES), 1, figsize=(10, 8), sharex=True)
    for i, ax in enumerate(axes):
        ax.plot(t, x[i], linewidth=2)
        ax.set_ylabel(STATE_NAMES[i])
        ax.grid(True)
    axes[0].set_title(f"Aircraft pitch - continuous open-loop step (delta = {DELTA_STEP} rad)")
    axes[-1].set_xlabel("Time [s]")
    fig.tight_layout()

    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / "aircraft_pitch_continuous.png"
    fig.savefig(path)
    print(f"\nPlot saved: {path}")


if __name__ == "__main__":
    main()
