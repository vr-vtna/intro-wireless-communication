"""Illustrative NR normal-CP numerology and transform precoding."""
import numpy as np

def numerology(mu: int):
    """Return spacing (Hz), nominal slot duration (s), useful symbol duration (s)."""
    if mu not in range(5):
        raise ValueError("supported illustrative numerologies: 0 through 4")
    spacing=15000*2**mu
    return spacing, .001/2**mu, 1/spacing

def resource_grid(n_rb: int, slots: int=1):
    """Empty normal-CP grid: 14 symbols per slot, 12 subcarriers per RB."""
    if n_rb<1 or slots<1:
        raise ValueError("positive dimensions required")
    return np.zeros((14*slots,12*n_rb),dtype=complex)

def uplink_waveform(symbols, nfft: int, transform_precoding=False):
    """Localized contiguous allocation; unitary transforms, no CP."""
    x=np.asarray(symbols,dtype=complex)
    if x.ndim<1 or not 0<x.shape[-1]<=nfft:
        raise ValueError("invalid allocation")
    if transform_precoding:
        x=np.fft.fft(x,axis=-1,norm="ortho")
    grid=np.zeros((*x.shape[:-1],nfft),complex)
    grid[...,:x.shape[-1]]=x
    return np.fft.ifft(grid,axis=-1,norm="ortho")

def papr_db(samples):
    p=abs(np.asarray(samples))**2
    mean=p.mean(axis=-1)
    if np.any(mean==0):
        raise ValueError("zero energy waveform")
    return 10*np.log10(p.max(axis=-1)/mean)
