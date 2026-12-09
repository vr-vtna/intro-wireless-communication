import numpy as np
import pytest
from wireless_sim.channels import free_space_path_loss_db, lognormal_shadowing_db, rayleigh_fading, ricean_fading

def test_path_loss_increases_20_db_per_distance_decade():
    loss = free_space_path_loss_db(np.array([10.0,100.0]), 900e6)
    assert loss[1]-loss[0] == pytest.approx(20.0)

def test_path_loss_rejects_zero_distance():
    with pytest.raises(ValueError):
        free_space_path_loss_db(0.0, 900e6)

def test_shadowing_reproducible():
    a = lognormal_shadowing_db(8.0,100,np.random.default_rng(42))
    b = lognormal_shadowing_db(8.0,100,np.random.default_rng(42))
    np.testing.assert_array_equal(a,b)

def test_rayleigh_average_power():
    h = rayleigh_fading(100_000,np.random.default_rng(42),2.0)
    assert np.mean(np.abs(h)**2) == pytest.approx(2.0,rel=0.02)

def test_ricean_has_specular_mean():
    h = ricean_fading(50_000,np.random.default_rng(42),6.0)
    assert abs(np.mean(h)) > 0.5
