import numpy as np
from tools.plotting import save_field

iy, ix = np.indices((128, 128))
c = np.exp(-((ix - 32.0)**2 + (iy - 32.0)**2) / (2 * 2.0**2))

row = np.linspace(0.0, 1.0, 128)
col = row[:, None]
print(row.shape, col.shape)

c_row = c + row
c_col = c + col
print((c + row).shape, (c + col).shape)

save_field(c_row, "learning/figs/d01_ex03_row.png",
           extent=[0, 64, 0, 64], title="c + row")
save_field(c_col, "learning/figs/d01_ex03_col.png",
           extent=[0, 64, 0, 64], title="c + col")

m0 = c.mean(axis=0)
m1 = c.mean(axis=1)
print(m0.shape, m1.shape)
assert abs(m1[32] - c[32, :].mean()) < 1e-12
assert abs(m0[32] - c[:, 32].mean()) < 1e-12

