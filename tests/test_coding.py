import numpy as np
from wireless_sim.coding import ldpc_encode,ldpc_decode,polar_encode,polar_bec_reliability,adaptive_goodput

def test_sparse_code():
    u=(np.arange(16)[:,None]>>np.arange(3,-1,-1))&1
    x=ldpc_encode(u)
    np.testing.assert_array_equal(ldpc_decode(20*(1-2*x)),u)

def test_polar_transform():
    u=np.random.default_rng(42).integers(0,2,(8,16))
    np.testing.assert_array_equal(polar_encode(polar_encode(u)),u)
    assert np.isclose(polar_bec_reliability(64,.3).mean(),.3)

def test_adaptation():
    np.testing.assert_array_equal(adaptive_goodput([-5,0,10],[0,10],[1,4]),[0,1,4])
