import numpy as np
from tools.plotting import save_field

rng = np.random.default_rng(0)
iy, ix = np.indices((128, 128))
gauss = np.exp(-((ix - 32.0)**2 + (iy -32.0)**2)/(2 * 2.0**2))
noise = 0.2 * rng.normal(size=(128,128))

c = gauss + noise

print("noise mean/std:", noise.mean(), noise.std())
print("c min/max:", c.min(), c.max())

mask = c > 0.5
print("shape/dtype:", mask.shape, mask.dtype)
print("count:", mask.sum())
print("覆盖率：", mask.sum()/c.size)

vals = c[mask]
print("选中个数：", vals.size)
print("范围：", vals.min(), vals.max())

vals[:] = 99.0
print("c 的 max 还是：", c.max())

c[mask] = 0.0
assert (c[mask] == 0).all(), "掩码区域没清理干净"
print("清零后 sum:", c.sum())

save_field(mask.astype(float), "learning/figs/d01_ex04_mask.png",
           cmap="gray", vmin=0, vmax=1, colorbar=False, title="mask = c > 0.5")
save_field(c, "learning/figs/d01_ex04_after.png",
           extent=[0, 64, 0, 64], title="field after c[mask] = 0")

sel = c[mask]
sel[:] = 99.0
assert (c[mask] == 0).all()
