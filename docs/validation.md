# Validation and figure generation

Install the package locally and run:

    python -m pip install -e ".[dev]"
    pytest
    python scripts/generate_visuals.py

The script executes all twelve notebooks using separate kernels and saves displayed figures as 300 DPI PNG and SVG files under each module's visuals directory. The JSON timing report includes kernel startup and figure export, so it is not identical to the PRD's simulation-only runtime target.

GitHub Actions runs the same commands and uploads the generated assets as a workflow artifact. Committing the generated assets and adding README galleries are separate release tasks. Colab execution must be checked independently.
