"""Shared plotting defaults for educational figures."""
import matplotlib.pyplot as plt

def apply_wireless_style() -> None:
    """Apply consistent Matplotlib defaults for technical figures."""
    plt.rcParams.update({
        "figure.figsize": (8.0, 5.0), "figure.dpi": 120, "savefig.dpi": 300,
        "axes.grid": True, "grid.alpha": 0.3, "axes.spines.top": False,
        "axes.spines.right": False, "font.size": 10, "axes.labelsize": 11,
        "axes.titlesize": 12, "legend.frameon": False,
    })
