# Performance acceptance

Run from an installed development environment:

    python scripts/benchmark_notebooks.py

The benchmark uses a fresh kernel per notebook and measures code-cell execution including imports and plot construction, but excludes kernel startup, package installation, display rendering and PNG/SVG export. The acceptance workflow records runner CPU information and uploads benchmark.json. Each of the twelve notebooks must finish in less than 15 seconds on the GitHub-hosted CPU runner. This does not establish performance on every laptop or Colab instance.

Independent Colab smoke tests and student/faculty review remain manual acceptance gates.
