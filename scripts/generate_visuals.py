"""Execute notebooks and export every displayed Matplotlib figure."""
from pathlib import Path
import os
import time
import json
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]

def main():
    os.environ["MPLBACKEND"] = "Agg"
    timings = {}
    for path in sorted(ROOT.glob("[0-9][0-9]_*/*.ipynb")):
        notebook = nbformat.read(path, as_version=4)
        target = path.parent / "visuals"
        target.mkdir(exist_ok=True)
        # Install only in Colab; CI already installs the local package.
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.source = "\n".join(line for line in cell.source.splitlines()
                    if not line.startswith("%pip install"))
        setup = nbformat.v4.new_code_cell(
            "import matplotlib.pyplot as plt\n"
            "from pathlib import Path\n"
            f"_target = Path({str(target)!r})\n"
            f"_stem = {path.stem!r}\n"
            "_count = 0\n"
            "def _export_show(*args, **kwargs):\n"
            "    global _count\n"
            "    for number in plt.get_fignums():\n"
            "        _count += 1\n"
            "        fig = plt.figure(number)\n"
            "        for ext in ('png', 'svg'):\n"
            "            fig.savefig(_target / f'{_stem}_{_count:02d}.{ext}', dpi=300, bbox_inches='tight')\n"
            "    plt.close('all')\n"
            "plt.show = _export_show\n"
        )
        notebook.cells.insert(0, setup)
        start = time.perf_counter()
        NotebookClient(notebook, timeout=120, kernel_name="python3",
                       resources={"metadata":{"path":str(ROOT)}}).execute()
        timings[str(path.relative_to(ROOT))] = round(time.perf_counter()-start, 3)
        print(path.name, timings[str(path.relative_to(ROOT))], "seconds", flush=True)
    (ROOT / "notebook_timings.json").write_text(json.dumps(timings, indent=2)+"\n")
    if len(timings) != 15:
        raise RuntimeError(f"Expected 15 notebooks, found {len(timings)}")

if __name__ == "__main__":
    main()
