"""Analytical BER expressions for basic coherent modulation."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray
from scipy.special import erfc

def q_function(x: NDArray[np.float64] | float) -> NDArray[np.float64]:
    """Gaussian Q-function."""
    return 0.5*erfc(np.asarray(x, dtype=float)/np.sqrt(2.0))

def bpsk_ber_awgn(eb_n0_linear: NDArray[np.float64] | float) -> NDArray[np.float64]:
    """Coherent BPSK bit-error probability in AWGN."""
    ratio = np.asarray(eb_n0_linear, dtype=float)
    if np.any(ratio < 0):
        raise ValueError("Eb/N0 must be non-negative")
    return q_function(np.sqrt(2.0*ratio))
