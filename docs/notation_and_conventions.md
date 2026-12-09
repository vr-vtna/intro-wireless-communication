# Notation and conventions

| Symbol | Meaning | Convention |
|---|---|---|
| d | Link distance | metres |
| fc | Carrier frequency | hertz internally |
| lambda | Wavelength | c/fc, metres |
| Pr, Pt | Received/transmitted power | watts unless stated |
| SNR | Signal-to-noise ratio | linear internally; dB for plots |
| K | Ricean specular-to-diffuse power ratio | report linear and dB values |

## Numerical conventions
- Use SI units internally.
- Convert to dB for display or equations explicitly defined in dB.
- Use NumPy Generator instances; avoid global random state.
- Examples use SEED = 42.
- Complex baseband noise with variance sigma-squared uses independent real and imaginary components each with variance sigma-squared over two.
- Unless stated otherwise, fading samples are normalized to unit average channel power.
- State SNR normalization explicitly for each BER simulation.

## Model caveats
- State assumptions such as antenna heights, reflection coefficient, fading normalization, and stationarity.
- The starter two-ray implementation is an illustrative coherent model, not a calibrated site-specific predictor.
