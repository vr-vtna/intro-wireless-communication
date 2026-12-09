"""Normalized fading statistics and illustrative isotropic scattering."""
import numpy as np
from scipy.special import j0
from scipy.stats import rice, rayleigh

def envelope_distribution(k_db=-np.inf):
    """Unit mean-square envelope distribution; -inf dB denotes Rayleigh."""
    k = 10.0**(k_db/10)
    scale = np.sqrt(1/(2*(1+k)))
    return rayleigh(scale=scale) if k == 0 else rice(np.sqrt(2*k), scale=scale)

def doppler_hz(frequency_hz, velocity_m_s):
    if frequency_hz <= 0 or velocity_m_s < 0:
        raise ValueError("invalid frequency or speed")
    return frequency_hz*velocity_m_s/299792458.

def clarke_correlation(lag_s, max_doppler_hz):
    return j0(2*np.pi*max_doppler_hz*np.asarray(lag_s))

def clarke_psd(frequency_hz, max_doppler_hz):
    """Two-sided normalized Doppler PSD; endpoints omitted (integrable singularities)."""
    if max_doppler_hz <= 0:
        raise ValueError("positive Doppler required")
    x = np.asarray(frequency_hz, dtype=float)/max_doppler_hz
    out = np.zeros_like(x)
    mask = np.abs(x)<1
    out[mask] = 1/(np.pi*max_doppler_hz*np.sqrt(1-x[mask]**2))
    return out

def correlated_rayleigh(time_s, max_doppler_hz, rng, n_waves=128):
    """Finite isotropic sum of sinusoids with independent random phases."""
    if max_doppler_hz < 0 or n_waves < 1:
        raise ValueError("invalid Doppler or wave count")
    t = np.asarray(time_s)
    angles = rng.uniform(0,2*np.pi,n_waves)
    phases = rng.uniform(0,2*np.pi,n_waves)
    return np.exp(1j*(2*np.pi*max_doppler_hz*t[...,None]*np.cos(angles)+phases)).sum(axis=-1)/np.sqrt(n_waves)

def rayleigh_lcr_afd(threshold, max_doppler_hz):
    """Positive-going LCR (Hz) and average fade duration (s), RMS-normalized threshold."""
    r = np.asarray(threshold,dtype=float)
    if np.any(r<=0) or max_doppler_hz<=0:
        raise ValueError("positive threshold and Doppler required")
    lcr = np.sqrt(2*np.pi)*max_doppler_hz*r*np.exp(-r*r)
    return lcr, -np.expm1(-r*r)/lcr

def rms_delay_spread(delays_s, powers):
    """Power-weighted RMS delay spread in seconds."""
    t,p = np.asarray(delays_s,dtype=float),np.asarray(powers,dtype=float)
    if t.shape!=p.shape or t.size==0 or np.any(t<0) or np.any(p<0) or p.sum()<=0:
        raise ValueError("invalid delay profile")
    p=p/p.sum()
    return float(np.sqrt(np.sum(p*(t-np.sum(p*t))**2)))

def frequency_correlation(offset_hz, delays_s, powers):
    """Normalized frequency correlation for uncorrelated scattering taps."""
    rms_delay_spread(delays_s,powers)
    p=np.asarray(powers,dtype=float)
    return np.sum(np.exp(-2j*np.pi*np.asarray(offset_hz)[...,None]*np.asarray(delays_s))*p/p.sum(),axis=-1)
