# Contributing

Contributions that improve correctness, reproducibility, accessibility, and teaching value are welcome.

## Development setup

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -e ".[dev]"
    pytest

On Windows PowerShell, activate the environment with .venv/Scripts/Activate.ps1.

## Expectations
- Keep mathematical models in src/wireless_sim/, not notebook-only implementations.
- Document units, assumptions, normalization, and valid parameter ranges.
- Use explicit NumPy random Generator instances for stochastic models.
- Add tests for normal, boundary, and invalid inputs.
- Keep notebooks focused and execute them from a clean environment.
- Generate original figures; do not copy textbook figures or copyrighted solutions.
- Prefer small, reviewable pull requests.

## Figures
Use the shared plotting helper, label axes with units, include meaningful legends, and save PNG (300 DPI) and SVG files.
