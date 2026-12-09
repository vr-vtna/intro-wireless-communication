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

def constellation(order: int):
    """Return unit-energy symbols indexed by binary bit labels (Gray on each axis)."""
    if order == 2:
        return np.array([-1,1],dtype=complex)
    if order not in (4,16,64):
        raise ValueError("supported orders: 2, 4, 16, 64")
    side = int(np.sqrt(order))
    levels = np.arange(side)*2-side+1
    gray = np.arange(side) ^ (np.arange(side)>>1)
    axis = np.empty(side)
    axis[gray] = levels
    return (axis[:,None]+1j*axis[None,:]).ravel()/np.sqrt(2*(order-1)/3)

def map_bits(bits, order: int):
    """Map consecutive MSB-first binary groups to normalized symbols."""
    points = constellation(order)
    k = int(np.log2(order))
    b = np.asarray(bits)
    if b.ndim != 1 or b.size % k or np.any((b!=0)&(b!=1)):
        raise ValueError("provide a binary vector with complete symbol groups")
    labels = b.reshape(-1,k).astype(int) @ (1 << np.arange(k-1,-1,-1))
    return points[labels]

def demap_symbols(samples, order: int):
    """Hard-decision nearest-neighbor detection, returning MSB-first bits."""
    points = constellation(order)
    k = int(np.log2(order))
    x = np.asarray(samples,dtype=complex).ravel()
    labels = np.argmin(abs(x[:,None]-points[None,:])**2,axis=1)
    return ((labels[:,None] >> np.arange(k-1,-1,-1)) & 1).ravel()

def bpsk_ber_rayleigh(eb_n0_linear):
    """Coherent BPSK/QPSK bit error under unit-power flat Rayleigh fading."""
    g = np.asarray(eb_n0_linear,dtype=float)
    if np.any(g<0):
        raise ValueError("Eb/N0 must be nonnegative")
    return .5*(1-np.sqrt(g/(1+g)))

def qam_ber_awgn_approx(eb_n0_linear, order: int):
    """Nearest-neighbor Gray square-QAM BER approximation; exact for QPSK."""
    if order not in (4,16,64):
        raise ValueError("square QAM order required")
    g=np.asarray(eb_n0_linear,dtype=float)
    if np.any(g<0):
        raise ValueError("Eb/N0 must be nonnegative")
    k=np.log2(order)
    return 4/k*(1-1/np.sqrt(order))*q_function(np.sqrt(3*k*g/(order-1)))

def simulate_ber(order: int, eb_n0_db: float, n_symbols: int, rng, fading: bool=False):
    """Coherent hard-decision BER, perfect receiver CSI, independent flat fades."""
    constellation(order)
    if n_symbols <= 0:
        raise ValueError("positive symbol count required")
    k=int(np.log2(order))
    bits=rng.integers(0,2,n_symbols*k)
    x=map_bits(bits,order)
    n0=10**(-eb_n0_db/10)/k
    noise=np.sqrt(n0/2)*(rng.standard_normal(n_symbols)+1j*rng.standard_normal(n_symbols))
    h=(rng.standard_normal(n_symbols)+1j*rng.standard_normal(n_symbols))/np.sqrt(2) if fading else np.ones(n_symbols)
    y=h*x+noise
    detected=demap_symbols(y/h,order)
    return float(np.mean(bits!=detected))
