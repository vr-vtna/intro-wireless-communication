import pytest
from wireless_sim.modulation import bpsk_ber_awgn, q_function

def test_q_function_at_zero():
    assert q_function(0.0) == pytest.approx(0.5)

def test_bpsk_ber_at_zero_ebn0():
    assert bpsk_ber_awgn(0.0) == pytest.approx(0.5)

def test_ber_decreases_with_ebn0():
    assert bpsk_ber_awgn(10.0) < bpsk_ber_awgn(1.0)
