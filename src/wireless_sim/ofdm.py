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

def ofdm_modulate(symbols, cp_length=0):
    """Unitary IFFT on the last axis, followed by cyclic prefix."""
    x=np.asarray(symbols,dtype=complex)
    if x.ndim<1 or x.shape[-1]==0 or not 0<=cp_length<=x.shape[-1]:
        raise ValueError("invalid symbol or prefix length")
    t=np.fft.ifft(x,axis=-1,norm="ortho")
    return np.concatenate((t[...,-cp_length:],t),axis=-1) if cp_length else t

def ofdm_demodulate(samples, cp_length=0):
    """Remove prefix and apply unitary FFT."""
    x=np.asarray(samples,dtype=complex)
    if x.ndim<1 or not 0<=cp_length<x.shape[-1]:
        raise ValueError("invalid samples or prefix length")
    return np.fft.fft(x[...,cp_length:],axis=-1,norm="ortho")

def subcarrier_spectrum(normalized_frequency, indices):
    """Continuous rectangular-pulse subcarrier spectra, frequency in spacing units."""
    return np.sinc(np.asarray(normalized_frequency)[...,None]-np.asarray(indices))

def simulate_ofdm_ber(eb_n0_db, cp_length, taps, rng, nfft=64, blocks=2000):
    """BPSK OFDM over a continuous stream with perfect channel knowledge.

    Eb/N0 refers to useful-symbol energy, excluding prefix overhead.
    """
    h=np.asarray(taps,dtype=complex)
    if h.ndim!=1 or h.size==0 or h.size>nfft or blocks<2 or not 0<=cp_length<=nfft:
        raise ValueError("invalid channel or OFDM dimensions")
    response=np.fft.fft(h,nfft)
    if np.any(abs(response)<1e-12):
        raise ValueError("channel has a spectral null")
    bits=rng.integers(0,2,(blocks,nfft))
    tx=ofdm_modulate(2*bits-1,cp_length).ravel()
    rx=np.convolve(tx,h)[:tx.size]
    n0=10.0**(-eb_n0_db/10)
    rx+=np.sqrt(n0/2)*(rng.normal(size=rx.size)+1j*rng.normal(size=rx.size))
    y=ofdm_demodulate(rx.reshape(blocks,nfft+cp_length),cp_length)
    detected=(np.real(y/response)>0).astype(int)
    return float(np.mean(detected[1:]!=bits[1:]))
