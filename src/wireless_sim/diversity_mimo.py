"""Starter diversity and MIMO utilities."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray

def maximal_ratio_combining(channel: NDArray[np.complex128], noise_variance: float = 1.0) -> float:
    """MRC output SNR for unit-energy symbols and equal branch noise variance."""
    h = np.asarray(channel, dtype=complex)
    if h.size == 0 or noise_variance <= 0:
        raise ValueError("channel must be non-empty and noise variance positive")
    return float(np.sum(np.abs(h)**2)/noise_variance)

def mimo_spectral_efficiency(channel: NDArray[np.complex128], snr_linear: float) -> float:
    """Compute log2 det(I + (SNR/Nt) H H^H), in bits/s/Hz."""
    h = np.asarray(channel, dtype=complex)
    if h.ndim != 2 or min(h.shape) == 0 or snr_linear < 0:
        raise ValueError("channel must be a non-empty matrix and SNR non-negative")
    nr, nt = h.shape
    sign, logdet = np.linalg.slogdet(np.eye(nr)+(snr_linear/nt)*(h@h.conj().T))
    if sign <= 0:
        raise ValueError("capacity matrix must be positive definite")
    return float(logdet/np.log(2.0))
