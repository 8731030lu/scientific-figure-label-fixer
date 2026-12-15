# -*- coding: utf-8 -*-
"""case3: two-panel figure, repeated target labels, hard symbol set (en target).
Targets: panel titles 'Thermodinamics'->'Thermodynamics' (both panels, typo),
         'absorbtion'->'absorption' (left panel y label),
         annotation 'DS = -12.3 J mol-1 K-1' -> 'ΔS° = −12.3 J·mol⁻¹·K⁻¹',
         right panel y label 'Wavelenght (nm)' -> 'Wavelength (nm)',
         left panel legend 'Expt' -> 'Experiment'.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = r"C:\Users\Lenovo\Documents\bohr\002\bohrium\validation"
rng = np.random.default_rng(11)

fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.6, 4.2), dpi=200)
# left: entropy vs temperature
T = np.linspace(280, 340, 14)
S = 60 + 0.55 * (T - 280) + rng.normal(0, 1.5, len(T))
axL.scatter(T, S, s=28, color="#1f6fb2", edgecolor="white", linewidth=0.5, label="Expt")
axL.set_xlabel("Temperature (K)")
axL.set_ylabel("absorbtion")
axL.set_title("Thermodinamics", fontsize=11)
axL.annotate("DS = -12.3 J mol-1 K-1", xy=(306, 92), xytext=(286, 96), fontsize=8.5,
             ha="center", arrowprops=dict(arrowstyle="->", color="0.3", lw=0.7))
axL.legend(loc="lower right", frameon=True)
axL.grid(alpha=0.3, lw=0.5)
# right: spectrum
w = np.linspace(400, 700, 40)
A = np.exp(-((w - 452) / 18) ** 2) + 0.08 * np.exp(-((w - 610) / 45) ** 2)
axR.plot(w, A, color="#c8372f", lw=1.8)
axR.set_xlabel("Wavelenght (nm)")
axR.set_ylabel("Absorbance (a.u.)")
axR.set_title("Thermodinamics", fontsize=11)
axR.grid(alpha=0.3, lw=0.5)
fig.tight_layout()
fig.savefig(f"{OUT}/case3_original.png")
plt.close(fig)
print("written case3_original.png")
