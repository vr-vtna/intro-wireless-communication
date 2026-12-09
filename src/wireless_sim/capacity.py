"""Shannon capacity calculations."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray

def awgn_capacity_bps_hz(snr_linear: NDArray[np.float64] | float) -> NDArray[np.float64]:
    """Ideal AWGN spectral efficiency log2(1 + SNR), in bits/s/Hz."""
    snr = np.asarray(snr_linear, dtype=float)
    if np.any(snr < 0):
        raise ValueError("SNR must be non-negative")
    return np.log2(1.0+snr)

def ergodic_capacity_bps_hz(snr_linear: float, channel_power: NDArray[np.float64]) -> float:
    """Monte Carlo estimate of E[log2(1 + SNR*|h|^2)]."""
    power = np.asarray(channel_power, dtype=float)
    if snr_linear < 0 or power.size == 0 or np.any(power < 0):
        raise ValueError("SNR and channel power samples must be non-negative and non-empty")
    return float(np.mean(np.log2(1.0+snr_linear*power)))
