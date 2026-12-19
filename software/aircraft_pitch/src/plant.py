"""Aircraft pitch plant model (CTMS, Aircraft Pitch: System Modeling).

States: x1 = alpha (angle of attack), x2 = q (pitch rate), x3 = theta (pitch angle).
Input:  delta (elevator deflection angle).
Output: theta.

Reference:
https://ctms.engin.umich.edu/CTMS/index.php?example=AircraftPitch&section=SystemModeling
"""

from pathlib import Path

import control as ct
import numpy as np

A = np.array([
    [-0.313, 56.7, 0.0],
    [-0.0139, -0.426, 0.0],
    [0.0, 56.7, 0.0],
])
B = np.array([[0.232], [0.0203], [0.0]])
C = np.array([[0.0, 0.0, 1.0]])
D = np.array([[0.0]])

TS = 0.01  # sample time [s], same as the HIL host loop
DELTA_STEP = 0.2  # elevator step input [rad], same as CTMS
SIM_TIME = 10.0  # simulation length [s]

STATE_NAMES = ["alpha [rad]", "q [rad/s]", "theta [rad]"]

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"


def continuous_model():
    """Return the continuous-time state-space model."""
    return ct.ss(A, B, C, D)


def discrete_model():
    """Return the discrete-time model (zero-order hold, TS)."""
    return ct.sample_system(continuous_model(), TS, method="zoh")
