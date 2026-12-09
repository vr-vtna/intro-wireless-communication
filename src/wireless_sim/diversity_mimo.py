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

def selection_snr(channel, noise_variance=1.0):
    """Selection-combining output SNR for unit-energy symbols."""
    h=np.asarray(channel,dtype=complex)
    if h.size==0 or noise_variance<=0:
        raise ValueError("nonempty channel and positive noise variance required")
    return np.max(abs(h)**2,axis=-1)/noise_variance

def diversity_ber(snr_linear, branches, rng, samples=100000, method="mrc"):
    """Average conditional coherent BPSK BER over independent Rayleigh branches."""
    from .modulation import bpsk_ber_awgn
    if branches<1 or samples<1 or method not in ("mrc","sc"):
        raise ValueError("invalid diversity configuration")
    power=rng.exponential(size=(samples,branches))
    gain=power.sum(axis=1) if method=="mrc" else power.max(axis=1)
    return np.array([np.mean(bpsk_ber_awgn(s*gain)) for s in np.atleast_1d(snr_linear)])

def alamouti_encode(symbols):
    """Two time slots by two antennas, with total unit power per slot for unit-energy symbols."""
    s=np.asarray(symbols,dtype=complex)
    if s.shape[-1]!=2:
        raise ValueError("last dimension must contain two symbols")
    a,b=s[...,0],s[...,1]
    return np.stack((np.stack((a,b),axis=-1),np.stack((-b.conj(),a.conj()),axis=-1)),axis=-2)/np.sqrt(2)

def alamouti_decode(received, channel):
    """Coherent 2x1 decoder; channel constant over both slots."""
    y,h=np.asarray(received,dtype=complex),np.asarray(channel,dtype=complex)
    if y.shape[-1]!=2 or h.shape[-1]!=2:
        raise ValueError("two slots and two channel coefficients required")
    a,b=h[...,0],h[...,1]
    norm=abs(a)**2+abs(b)**2
    if np.any(norm==0):
        raise ValueError("zero channel")
    return np.sqrt(2)*np.stack((a.conj()*y[...,0]+b*y[...,1].conj(),b.conj()*y[...,0]-a*y[...,1].conj()),axis=-1)/norm[...,None]

def ergodic_mimo_capacity(snr_linear, nr, nt, rng, samples=5000):
    """Equal transmit power, IID unit-power Rayleigh entries, receiver CSI."""
    if min(nr,nt,samples)<1:
        raise ValueError("positive dimensions and sample count required")
    h=(rng.normal(size=(samples,nr,nt))+1j*rng.normal(size=(samples,nr,nt)))/np.sqrt(2)
    eig=np.linalg.svd(h,compute_uv=False)**2
    return np.array([np.mean(np.sum(np.log2(1+s*eig/nt),axis=-1)) for s in np.atleast_1d(snr_linear)])
