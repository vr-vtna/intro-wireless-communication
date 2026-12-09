"""Large- and small-scale wireless channel models."""
from __future__ import annotations
import numpy as np
from numpy.typing import NDArray

def free_space_path_loss_db(distance_m: NDArray[np.float64] | float, frequency_hz: float) -> NDArray[np.float64]:
    """Free-space path loss in dB; distance is metres and frequency is Hz."""
    distance = np.asarray(distance_m, dtype=float)
    if frequency_hz <= 0 or np.any(distance <= 0):
        raise ValueError("distance_m and frequency_hz must be positive")
    wavelength = 299_792_458.0 / frequency_hz
    return 20.0 * np.log10(4.0 * np.pi * distance / wavelength)

def two_ray_received_power(distance_m: NDArray[np.float64] | float, tx_power_w: float, tx_height_m: float, rx_height_m: float, frequency_hz: float) -> NDArray[np.float64]:
    """Ideal coherent two-ray received power in watts (illustrative, not site-calibrated)."""
    d = np.asarray(distance_m, dtype=float)
    if np.any(d <= 0) or min(tx_power_w, tx_height_m, rx_height_m, frequency_hz) <= 0:
        raise ValueError("distance, power, heights, and frequency must be positive")
    wavelength = 299_792_458.0 / frequency_hz
    direct_length = np.hypot(d, tx_height_m - rx_height_m)
    direct = np.sqrt(tx_power_w) / direct_length
    r = np.sqrt(d**2 + (tx_height_m + rx_height_m)**2)
    delta = 4 * tx_height_m * rx_height_m / (r + direct_length)
    reflected = -np.sqrt(tx_power_w) * np.exp(-2j*np.pi*delta/wavelength) / r
    return (wavelength/(4*np.pi))**2 * np.abs(direct + reflected)**2

def lognormal_shadowing_db(sigma_db: float, size: int | tuple[int, ...], rng: np.random.Generator) -> NDArray[np.float64]:
    """Generate zero-mean Gaussian shadowing offsets in dB."""
    if sigma_db < 0:
        raise ValueError("sigma_db must be non-negative")
    return rng.normal(0.0, sigma_db, size)

def rayleigh_fading(size: int | tuple[int, ...], rng: np.random.Generator, average_power: float = 1.0) -> NDArray[np.complex128]:
    """Circular complex Gaussian fading with requested mean power."""
    if average_power <= 0:
        raise ValueError("average_power must be positive")
    scale = np.sqrt(average_power/2.0)
    return scale*(rng.standard_normal(size) + 1j*rng.standard_normal(size))

def ricean_fading(size: int | tuple[int, ...], rng: np.random.Generator, k_factor_db: float, average_power: float = 1.0) -> NDArray[np.complex128]:
    """Normalized Ricean fading. K is specular/diffuse power; K=0 dB means K=1."""
    if average_power <= 0:
        raise ValueError("average_power must be positive")
    k = 10.0**(k_factor_db/10.0)
    diffuse_power = average_power/(k+1.0)
    specular = np.sqrt(average_power*k/(k+1.0))
    diffuse = np.sqrt(diffuse_power/2.0)*(rng.standard_normal(size)+1j*rng.standard_normal(size))
    return specular + diffuse

def two_ray_breakpoint_m(tx_height_m: float, rx_height_m: float, frequency_hz: float) -> float:
    """Intersection of Friis and far-distance two-ray power asymptotes."""
    if min(tx_height_m, rx_height_m, frequency_hz) <= 0:
        raise ValueError("heights and frequency must be positive")
    return 4 * np.pi * tx_height_m * rx_height_m * frequency_hz / 299_792_458.0

def shadowing_outage_probability(fade_margin_db, sigma_db: float):
    """Probability that Gaussian received-power offset falls below minus margin."""
    from scipy.special import ndtr
    if sigma_db <= 0:
        raise ValueError("sigma_db must be positive")
    return ndtr(-np.asarray(fade_margin_db, dtype=float) / sigma_db)
