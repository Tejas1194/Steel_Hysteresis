"""Hysteresis loops and energy loss for mild steel under cyclic loading.

Reads the test data in data/, converts it to stress and strain, plots the
loops and works out the energy lost in each cycle.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
LOADS_KN = [5, 8.5, 11, 15]
AREA_MM2 = np.pi * 6**2 / 4  # specimen is 6 mm in diameter
LENGTH_MM = 33.41            # length used to turn displacement into strain
CYCLE = 2                    # the cycle compared between loads


def load_test(load):
    """Return one test with stress (MPa) and strain columns added."""
    data = pd.read_csv(HERE / "data" / f"{load}kN.csv")
    data["stress"] = data["force_kN"] * 1000 / AREA_MM2
    data["strain"] = data["displacement_mm"] / LENGTH_MM
    return data


def loop_energy(loop):
    """Area inside one closed loop (shoelace formula), in kJ per cubic meter."""
    x, y = loop["strain"].to_numpy(), loop["stress"].to_numpy()
    area = abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) / 2
    return area * 1000  # 1 MPa of stress times strain is 1000 kJ/m3


def main():
    tests = {load: load_test(load) for load in LOADS_KN}
    energy = {
        load: [loop_energy(loop) for _, loop in test.groupby("cycle")]
        for load, test in tests.items()
    }

    print(f"{'Load (kN)':>9} {'Peak stress (MPa)':>18} {'Energy, cycle 2 (kJ/m3)':>24}")
    for load, test in tests.items():
        print(f"{load:>9} {test['stress'].max():>18.0f} {energy[load][CYCLE - 1]:>24.1f}")

    colors = ["#6aa6f0", "#3f7fdc", "#1f5fc4", "#0b2f6b"]

    fig, axes = plt.subplots(1, 4, figsize=(13, 3.8), sharex=True, sharey=True)
    for ax, (load, test), color in zip(axes, tests.items(), colors):
        loop = test[test["cycle"] == CYCLE]
        closed = pd.concat([loop, loop.iloc[:1]])
        ax.axhline(0, color="lightgray", lw=0.8, zorder=0)
        ax.axvline(0, color="lightgray", lw=0.8, zorder=0)
        ax.plot(closed["strain"] * 100, closed["stress"], color=color, lw=1.6)
        ax.set(xlabel="Strain (%)", title=f"{load} kN: {energy[load][CYCLE - 1]:.0f} kJ/m³ lost")
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("Stress (MPa)")
    fig.savefig(HERE / "images" / "loops.png", dpi=150, bbox_inches="tight")

    fig, ax = plt.subplots(figsize=(8, 5))
    for (load, values), color in zip(energy.items(), colors):
        ax.plot(range(1, len(values) + 1), values, marker="o", ms=4, color=color, label=f"{load} kN")
    ax.set(xlabel="Cycle", ylabel="Energy lost (kJ/m³)", title="Energy lost in each cycle", ylim=0)
    ax.legend(title="Maximum load", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HERE / "images" / "energy.png", dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    main()
