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

def rayleigh_outage_capacity_bps_hz(snr_linear, outage_probability: float):
    """Fixed-rate capacity at outage probability epsilon, unit-mean exponential power."""
    snr = np.asarray(snr_linear, dtype=float)
    if np.any(~np.isfinite(snr)) or np.any(snr < 0) or not 0 < outage_probability < 1:
        raise ValueError("finite nonnegative SNR and outage probability in (0,1) required")
    return np.log1p(-snr*np.log1p(-outage_probability))/np.log(2)

def water_filling(gains, total_power: float):
    """Allocate power over parallel unit-noise channels; return allocation and water level.

    Gains are power gains divided by noise power. Zero-gain channels receive no power.
    """
    g = np.asarray(gains, dtype=float)
    if g.ndim != 1 or g.size == 0 or np.any(~np.isfinite(g)) or np.any(g < 0) or not np.isfinite(total_power) or total_power < 0:
        raise ValueError("finite nonnegative gains and power required")
    p = np.zeros_like(g)
    active = g > 0
    if not np.any(active):
        if total_power > 0:
            raise ValueError("at least one positive gain required")
        return p, 0.
    floors = 1/g[active]
    ordered = np.sort(floors)
    if total_power == 0:
        return p, float(ordered[0])
    levels = (total_power + np.cumsum(ordered))/np.arange(1, ordered.size+1)
    n = np.count_nonzero(levels > ordered)
    level = float(levels[max(n,1)-1])
    p[active] = np.maximum(level-floors,0)
    return p, level
