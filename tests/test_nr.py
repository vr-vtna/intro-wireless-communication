import numpy as np
from wireless_sim.nr import numerology,resource_grid,uplink_waveform,papr_db

def test_numerology():
    assert numerology(1)==(30000,.0005,1/30000)
    assert resource_grid(10,2).shape==(28,120)

def test_energy():
    x=np.arange(12)+1j
    for precoding in (False,True):
        y=uplink_waveform(x,64,precoding)
        np.testing.assert_allclose(np.sum(abs(y)**2),np.sum(abs(x)**2))
    np.testing.assert_allclose(papr_db(np.ones(8)),0)
