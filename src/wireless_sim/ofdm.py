"""OFDM cyclic-prefix helpers."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray

def add_cyclic_prefix(time_samples: NDArray[np.complex128], cp_length: int) -> NDArray[np.complex128]:
    """Prepend a cyclic prefix to a one-dimensional OFDM symbol."""
    x = np.asarray(time_samples, dtype=complex)
    if x.ndim != 1 or x.size == 0 or cp_length < 0 or cp_length > x.size:
        raise ValueError("provide a non-empty 1-D symbol and valid prefix length")
    return x.copy() if cp_length == 0 else np.concatenate((x[-cp_length:], x))

def remove_cyclic_prefix(received_samples: NDArray[np.complex128], cp_length: int) -> NDArray[np.complex128]:
    """Remove a cyclic prefix from a one-dimensional received symbol."""
    x = np.asarray(received_samples, dtype=complex)
    if x.ndim != 1 or x.size == 0 or cp_length < 0 or cp_length >= x.size:
        raise ValueError("provide a non-empty 1-D input and valid prefix length")
    return x[cp_length:].copy()
