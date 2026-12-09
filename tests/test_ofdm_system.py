import numpy as np
from wireless_sim.ofdm import ofdm_modulate,ofdm_demodulate,subcarrier_spectrum,simulate_ofdm_ber

def test_roundtrip():
    x=np.arange(16).reshape(2,8)+1j
    np.testing.assert_allclose(ofdm_demodulate(ofdm_modulate(x,3),3),x,atol=1e-12)

def test_orthogonality():
    np.testing.assert_allclose(subcarrier_spectrum(np.arange(5),np.arange(5)),np.eye(5),atol=1e-12)

def test_circular_channel():
    rng=np.random.default_rng(42)
    x=rng.normal(size=16)+1j*rng.normal(size=16)
    h=np.array([1,.4j,.2])
    y=np.convolve(ofdm_modulate(x,2),h)[:18]
    np.testing.assert_allclose(ofdm_demodulate(y,2),np.fft.fft(h,16)*x,atol=1e-12)

def test_high_snr_flat_channel():
    assert simulate_ofdm_ber(30,0,[1],np.random.default_rng(42),blocks=100)==0
