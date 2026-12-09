import numpy as np
from wireless_sim.ofdm import add_cyclic_prefix, remove_cyclic_prefix

def test_cyclic_prefix_round_trip():
    symbol = np.array([1+1j,2+0j,3-1j])
    prefixed = add_cyclic_prefix(symbol,2)
    np.testing.assert_array_equal(prefixed,np.array([2+0j,3-1j,*symbol]))
    np.testing.assert_array_equal(remove_cyclic_prefix(prefixed,2),symbol)
