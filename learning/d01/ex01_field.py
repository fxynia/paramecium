import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

c = np.zeros((128,128), dtype=float)
print(c.shape, c.dtype)

iy, ix = np.indices((128,128))

c = np.exp(-((ix - 32.0)**2 + (iy - 32.0)**2) / (2 * 2.0**2))
print(c.max(), c.sum())

fig, ax = plt.subplots(figsize=(5,5))
im = ax.imshow(c, origin="lower", extent=[0, 64, 0, 64])
fig.colorbar(im, ax=ax, label="c")
ax.set_xlabel("x"); ax.set_ylabel("y")
fig.savefig("learning/figs/d01_ex01_field.png", dpi=120, bbox_inches="tight")

