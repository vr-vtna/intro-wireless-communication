"""Measure notebook code execution, excluding kernel startup and figure export."""
import json
import platform
import time
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]

def main():
    results = {}
    for path in sorted(ROOT.glob("[0-9][0-9]_*/*.ipynb")):
        nb = nbformat.read(path, as_version=4)
        for cell in nb.cells:
            if cell.cell_type == "code":
                cell.source = "\n".join(line for line in cell.source.splitlines()
                                        if not line.startswith("%pip install"))
        nb.cells.insert(0, nbformat.v4.new_code_cell(
            "import matplotlib\nmatplotlib.use('Agg')\nimport matplotlib.pyplot as plt\n"
            "plt.show = lambda *a, **k: plt.close('all')"))
        client = NotebookClient(nb, timeout=120, kernel_name="python3",
                                resources={"metadata": {"path": str(ROOT)}})
        with client.setup_kernel():
            client.execute_cell(nb.cells[0], 0)
            start = time.perf_counter()
            for i, cell in enumerate(nb.cells[1:], 1):
                if cell.cell_type == "code":
                    client.execute_cell(cell, i)
            elapsed = time.perf_counter() - start
        results[str(path.relative_to(ROOT))] = round(elapsed, 3)
        print(path.name, round(elapsed, 3), flush=True)
    report = {"platform": platform.platform(), "processor": platform.processor(),
              "python": platform.python_version(), "limit_seconds": 15,
              "seconds": results}
    (ROOT / "benchmark.json").write_text(json.dumps(report, indent=2)+"\n")
    if len(results) != 15 or any(v >= 15 for v in results.values()):
        raise SystemExit("Notebook count or runtime acceptance failed")

if __name__ == "__main__":
    main()
