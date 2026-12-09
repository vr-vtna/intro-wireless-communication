import numpy as np
import pytest
from wireless_sim.channels import two_ray_received_power, two_ray_breakpoint_m, shadowing_outage_probability

def test_far_distance_two_ray():
    d = 1e6
    assert two_ray_received_power(d, 1., 30., 2., 900e6) == pytest.approx((30*2)**2/d**4, rel=0.001)

def test_breakpoint_frequency_scaling():
    assert two_ray_breakpoint_m(30,2,1800e6) == pytest.approx(2*two_ray_breakpoint_m(30,2,900e6))

def test_outage():
    np.testing.assert_allclose(shadowing_outage_probability([0,8],8),[0.5,0.1586552539])
