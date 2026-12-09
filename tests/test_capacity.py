import numpy as np
import pytest
from wireless_sim.capacity import awgn_capacity_bps_hz, ergodic_capacity_bps_hz

def test_zero_snr_capacity():
    assert awgn_capacity_bps_hz(0.0) == 0.0

def test_shannon_capacity():
    assert awgn_capacity_bps_hz(3.0) == pytest.approx(2.0)

def test_ergodic_capacity_for_constant_channel():
    assert ergodic_capacity_bps_hz(3.0,np.ones(100)) == pytest.approx(2.0)
