import numpy as np
import pytest
from wireless_sim.capacity import water_filling, rayleigh_outage_capacity_bps_hz

def test_equal_gains():
    p,level=water_filling([2,2,2],3)
    np.testing.assert_allclose(p,[1,1,1])
    assert level==pytest.approx(1.5)

def test_cutoff_and_budget():
    g=np.array([.1,1,4,0])
    p,level=water_filling(g,2)
    assert p[0]==p[3]==0
    assert p.sum()==pytest.approx(2)
    np.testing.assert_allclose(p[p>0]+1/g[p>0],level)
    assert np.log2(1+g*p).sum()>=np.log2(1+g*.5).sum()

def test_zero_power():
    p,_=water_filling([1,2],0)
    np.testing.assert_array_equal(p,[0,0])

def test_outage_quantile():
    assert rayleigh_outage_capacity_bps_hz(0,.1)==0
    c=rayleigh_outage_capacity_bps_hz(10,.1)
    assert -np.expm1(-(2**c-1)/10)==pytest.approx(.1)
