"""Cross-module analytical regression checks."""
import numpy as np
import pytest
from scipy.integrate import quad
from wireless_sim.channels import ricean_fading, rayleigh_fading, two_ray_received_power
from wireless_sim.fading import clarke_psd, envelope_distribution
from wireless_sim.capacity import water_filling, ergodic_capacity_bps_hz, awgn_capacity_bps_hz
from wireless_sim.modulation import qam_ber_awgn_approx, bpsk_ber_awgn
from wireless_sim.diversity_mimo import alamouti_encode, mimo_spectral_efficiency
from wireless_sim.ofdm import ofdm_modulate

def test_ricean_rayleigh_limit():
    a=ricean_fading(1000,np.random.default_rng(42),-np.inf)
    b=rayleigh_fading(1000,np.random.default_rng(42))
    np.testing.assert_allclose(a,b)

def test_clarke_psd_normalization():
    assert quad(lambda f: float(clarke_psd(f,100)), -100,100)[0]==pytest.approx(1,rel=1e-7)

def test_two_ray_far_field_slope():
    p=two_ray_received_power(np.array([1e5,1e6]),1,30,2,900e6)
    assert 10*np.log10(p[1]/p[0])==pytest.approx(-40,abs=.01)

def test_jensen_bound():
    p=np.array([0.,.5,1.,2.5])
    assert ergodic_capacity_bps_hz(10,p)<=awgn_capacity_bps_hz(10*p.mean())

def test_water_filling_kkt():
    g=np.array([.1,.5,1.,2.,5.])
    for budget in (.01,1.,10.):
        p,mu=water_filling(g,budget)
        assert p.sum()==pytest.approx(budget)
        assert np.all(p>=0)
        np.testing.assert_allclose(1/g[p>0]+p[p>0],mu)
        assert np.all(1/g[p==0]>=mu)

def test_qpsk_exact_ber():
    g=np.geomspace(.01,100,30)
    np.testing.assert_allclose(qam_ber_awgn_approx(g,4),bpsk_ber_awgn(g))

def test_alamouti_orthogonality():
    s=np.array([1+2j,3-1j])
    x=alamouti_encode(s)
    np.testing.assert_allclose(x.conj().T@x,np.eye(2)*np.sum(abs(s)**2)/2,atol=1e-12)

def test_rank_one_capacity():
    h=np.ones((2,2))
    assert mimo_spectral_efficiency(h,10)==pytest.approx(np.log2(21))

def test_ofdm_parseval():
    x=np.random.default_rng(42).normal(size=(4,64))+1j
    np.testing.assert_allclose(np.sum(abs(ofdm_modulate(x))**2,axis=-1),np.sum(abs(x)**2,axis=-1))
