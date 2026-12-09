import numpy as np
import pytest
from wireless_sim.diversity_mimo import selection_snr,maximal_ratio_combining,alamouti_encode,alamouti_decode,mimo_spectral_efficiency,ergodic_mimo_capacity

def test_combining():
    h=np.array([1,2j])
    assert selection_snr(h)==4
    assert maximal_ratio_combining(h)==5

def test_alamouti_roundtrip():
    s=np.array([1+2j,-3+1j])
    h=np.array([.5+.2j,.7-.1j])
    x=alamouti_encode(s)
    np.testing.assert_allclose(alamouti_decode(x@h,h),s)
    assert np.sum(abs(x)**2)==pytest.approx(np.sum(abs(s)**2))

def test_mimo_identity():
    assert mimo_spectral_efficiency(np.eye(2),2)==pytest.approx(2)

def test_zero_snr():
    np.testing.assert_allclose(ergodic_mimo_capacity([0],2,2,np.random.default_rng(42)),[0])
