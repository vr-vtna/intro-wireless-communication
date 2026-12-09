import numpy as np
import pytest
from wireless_sim.modulation import constellation,map_bits,demap_symbols,simulate_ber,bpsk_ber_awgn,bpsk_ber_rayleigh

@pytest.mark.parametrize("order",[2,4,16,64])
def test_mapping(order):
    k=int(np.log2(order))
    bits=((np.arange(order)[:,None]>>np.arange(k-1,-1,-1))&1).ravel()
    points=map_bits(bits,order)
    assert np.mean(abs(points)**2)==pytest.approx(1)
    np.testing.assert_array_equal(demap_symbols(points,order),bits)

@pytest.mark.parametrize("order",[4,16,64])
def test_gray_neighbors(order):
    c=constellation(order)
    d=abs(c[:,None]-c[None,:])
    minimum=d[d>0].min()
    for i,j in zip(*np.where(np.isclose(d,minimum))):
        assert int(i^j).bit_count()==1

def test_monte_carlo_bpsk():
    assert simulate_ber(2,3,200000,np.random.default_rng(42))==pytest.approx(bpsk_ber_awgn(10**.3),abs=.002)
    assert simulate_ber(2,3,200000,np.random.default_rng(42),True)==pytest.approx(bpsk_ber_rayleigh(10**.3),abs=.003)
