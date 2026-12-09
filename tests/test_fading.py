import numpy as np
import pytest
from wireless_sim.fading import *

def test_envelope_power():
    for k in (-np.inf,0,3,10):
        assert envelope_distribution(k).moment(2)==pytest.approx(1)

def test_doppler_correlation():
    assert clarke_correlation(0,100)==pytest.approx(1)
    assert doppler_hz(299792458,10)==pytest.approx(10)

def test_lcr_afd():
    lcr,afd=rayleigh_lcr_afd(.5,100)
    assert lcr*afd==pytest.approx(1-np.exp(-.25))

def test_delay_spread():
    assert rms_delay_spread([0,2e-6],[1,1])==pytest.approx(1e-6)
    assert abs(frequency_correlation(0,[0,2e-6],[1,1]))==pytest.approx(1)
