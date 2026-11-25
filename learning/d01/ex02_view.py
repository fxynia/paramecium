import numpy as np

c = np.zeros((128,128), dtype=float)
print(c.shape, c.dtype)

iy, ix = np.indices((128,128))

c = np.exp(-((ix - 32.0)**2 + (iy - 32.0)**2) / (2 * 2.0**2))
print(c.max(), c.sum())

sub = c[48:80, 48:80]
print(sub.shape)

print(np.shares_memory(sub, c))
print(sub.base is c)

sub[0, 0] = 9.0
print(c[48, 48])

sub2 = sub.copy()
sub2[0, 0] = -1.0
print(c[48, 48])
print(sub2.base)

print(c.sum())
c[16:49, 16:49] = 0.0
print(c.sum())
