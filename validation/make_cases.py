# -*- coding: utf-8 -*-
"""Build two self-made validation cases for the label-fixer skill.
case1: bilingual (zh+en) target; typo + missing subscript + unit style + short->long bilingual title.
case2: English-only target; typo + unit style + short->long legend label.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
OUT = r"C:\Users\Lenovo\Documents\bohr\002\bohrium\validation"

# ---------------- case 1: activation energy plot (bilingual target) ----------------
fig, ax = plt.subplots(figsize=(7.2, 5.2), dpi=200)
x = np.linspace(2.6, 3.6, 12)
lnk = -4.1 - 0.92 * x
lnk_noisy = lnk + rng.normal(0, 0.06, len(x))
ax.scatter(x, lnk_noisy, s=36, color="#1f6fb2", edgecolor="white", linewidth=0.6, label="CO2")
# regression line
coef = np.polyfit(x, lnk_noisy, 1)
ax.plot(x, np.polyval(coef, x), color="#c8372f", lw=1.6, zorder=3)
ax.set_xlabel("Temprature (K)")
ax.set_ylabel("k (s-1)")
ax.set_title("Activation energy", fontsize=12)
ax.annotate("k = 1.23e-5 s-1", xy=(3.28, -6.6), xytext=(3.28, -6.2),
            fontsize=9, ha="center",
            arrowprops=dict(arrowstyle="->", color="0.3", lw=0.8))
ax.legend(loc="upper right", frameon=True)
ax.grid(alpha=0.3, lw=0.5)
fig.tight_layout()
fig.savefig(f"{OUT}/case1_original.png")
plt.close(fig)

# ---------------- case 2: humidity dose-response (English-only target) ----------------
fig, ax = plt.subplots(figsize=(7.0, 4.8), dpi=200)
rh = np.array([30, 45, 60, 75, 90])
ctrl = np.array([8.2, 9.5, 11.0, 12.1, 13.4])
treat = np.array([6.1, 6.4, 6.9, 7.0, 6.6])
ax.plot(rh, ctrl, "o-", color="#1f6fb2", lw=1.6, ms=6, label="Ctrl")
ax.plot(rh, treat, "s--", color="#c8372f", lw=1.6, ms=6, label="Treat")
ax.set_xlabel("Realtive humidity (%)")
ax.set_ylabel("Concentration (ug m-3)")
ax.set_title("Dose response", fontsize=12)
ax.legend(loc="upper left", frameon=True)
ax.grid(alpha=0.3, lw=0.5)
fig.tight_layout()
fig.savefig(f"{OUT}/case2_original.png")
plt.close(fig)

print("written case1_original.png, case2_original.png")
