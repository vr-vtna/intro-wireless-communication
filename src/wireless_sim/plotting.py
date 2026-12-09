"""Shared plotting defaults for educational figures."""
import matplotlib.pyplot as plt
from cycler import cycler

def apply_wireless_style() -> None:
    """Apply accessible Okabe-Ito colors and consistent figure defaults."""
    plt.rcParams.update({
        "figure.figsize": (8.0, 5.0), "figure.dpi": 120, "savefig.dpi": 300,
        "axes.grid": True, "grid.alpha": 0.3, "axes.spines.top": False,
        "axes.spines.right": False, "font.size": 10, "axes.labelsize": 11,
        "axes.titlesize": 12, "legend.frameon": False,
        "axes.prop_cycle": cycler(color=["#0072B2","#E69F00","#009E73","#D55E00","#CC79A7","#56B4E9","#000000","#F0E442"]),
        "svg.hashsalt": "wireless-sim",
    })
