"""教学演示：7→8→5 小网络的前向传播动画。

运行：
    cd ~/codes/paramecium && source .venv/bin/activate
    python learning/demos/nn_forward.py

产出：
    learning/figs/nn_forward.gif   动画（约 6 秒）
    learning/figs/nn_forward.png   第一帧静图

说明：
- 权重随机初始化（未训练），所以输出没有"正确与否"，只是展示前向传播怎么算。
- 输入是模拟的 60 个时间步：4 个方向浓度 + 接触 + 自身能量 + 偏置。
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

# ---------------------------------------------------------------- 网络参数
rng = np.random.default_rng(0)
n_in, n_hid, n_out = 7, 8, 5

W1 = rng.normal(0.0, 0.8, size=(n_hid, n_in))   # 隐藏层权重
b1 = rng.normal(0.0, 0.2, size=n_hid)
W2 = rng.normal(0.0, 0.8, size=(n_out, n_hid))  # 输出层权重
b2 = rng.normal(0.0, 0.2, size=n_out)

def forward(x):
    """前向传播：返回隐藏层激活和输出（这就是网络的全部计算）。"""
    h = np.tanh(W1 @ x + b1)      # (8,)
    y = np.tanh(W2 @ h + b2)      # (5,)
    return h, y

# ---------------------------------------------------------------- 输入序列
N = 40
t = np.linspace(0, 2 * np.pi, N)
X = np.stack([
    0.5 + 0.5 * np.sin(t),            # front
    0.5 + 0.5 * np.sin(t + np.pi),    # back
    0.5 + 0.3 * np.sin(2 * t),        # left
    0.5 + 0.3 * np.cos(2 * t),        # right
    (np.sin(3 * t) > 0.8).astype(float),  # contact
    np.linspace(1.0, 0.6, N),         # energy（内感受）
    np.ones(N),                       # bias
], axis=1)

in_names = ["front", "back", "left", "right", "contact", "energy", "bias"]
out_names = ["forward", "turn", "backward", "eat", "edit"]

# ---------------------------------------------------------------- 画布布局
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(9.5, 4.6), gridspec_kw={"width_ratios": [2.2, 1]}
)

ax1.set_xlim(-0.55, 2.55)
ax1.set_ylim(-0.9, n_hid - 2.0 + 0.9)
ax1.axis("off")
ax1.set_title("forward pass: 7 -> 8 -> 5", fontsize=12)

xs = [0.0, 1.0, 2.0]

def ys(n, span):
    """把 n 个节点均匀排在高度 span 上。"""
    return np.linspace(-0.3, span - 0.3, n)

y_in = ys(n_in, 6.6)
y_hid = ys(n_hid, 6.6)
y_out = ys(n_out, 6.6)

# 边：输入->隐藏
edges1 = []
for j in range(n_hid):
    for i in range(n_in):
        (ln,) = ax1.plot([xs[0], xs[1]], [y_in[i], y_hid[j]], lw=0.8)
        edges1.append((ln, i, j, W1[j, i]))
# 边：隐藏->输出
edges2 = []
for k in range(n_out):
    for j in range(n_hid):
        (ln,) = ax1.plot([xs[1], xs[2]], [y_hid[j], y_out[k]], lw=0.8)
        edges2.append((ln, j, k, W2[k, j]))

# 节点
nodes_in = ax1.scatter(xs[0] * np.ones(n_in), y_in, s=180, zorder=3,
                       edgecolors="k", linewidths=0.6)
nodes_hid = ax1.scatter(xs[1] * np.ones(n_hid), y_hid, s=220, zorder=3,
                        edgecolors="k", linewidths=0.6)
nodes_out = ax1.scatter(xs[2] * np.ones(n_out), y_out, s=220, zorder=3,
                        edgecolors="k", linewidths=0.6)

in_text = [ax1.text(xs[0] - 0.12, y_in[i], in_names[i], ha="right", va="center",
                    fontsize=9) for i in range(n_in)]
out_text = [ax1.text(xs[2] + 0.12, y_out[k], out_names[k], ha="left", va="center",
                     fontsize=9) for k in range(n_out)]

# 右侧：输出条形图
bars = ax2.barh(out_names, np.zeros(n_out), color="tab:blue")
ax2.set_xlim(-1.05, 1.05)
ax2.set_xlabel("action output (tanh, -1..1)")
ax2.set_title("outputs")
ax2.axvline(0, color="k", lw=0.6)
status = ax2.text(0.02, 0.98, "", transform=ax2.transAxes, va="top", fontsize=9)

CMAP = plt.get_cmap("coolwarm")
NORM = matplotlib.colors.Normalize(-1, 1)

def update(frame):
    x = X[frame]
    h, y = forward(x)

    # 节点颜色 = 激活值
    nodes_in.set_array(x)
    nodes_in.set_clim(-1, 1)
    nodes_in.set_cmap("viridis")
    nodes_hid.set_array(h)
    nodes_hid.set_clim(-1, 1)
    nodes_hid.set_cmap(CMAP)
    nodes_out.set_array(y)
    nodes_out.set_clim(-1, 1)
    nodes_out.set_cmap(CMAP)

    # 边：颜色按权重符号，透明度按 |权重 × 上游激活|（信号强度）
    for ln, i, j, w in edges1:
        a = min(1.0, 0.12 + 0.7 * abs(w * x[i]))
        ln.set_color("#c0392b" if w > 0 else "#2c3e50")
        ln.set_alpha(a)
    for ln, j, k, w in edges2:
        a = min(1.0, 0.12 + 0.7 * abs(w * h[j]))
        ln.set_color("#c0392b" if w > 0 else "#2c3e50")
        ln.set_alpha(a)

    # 输出条
    for bar, v in zip(bars, y):
        bar.set_width(v)
        bar.set_color(CMAP(NORM(v)))

    status.set_text(f"t = {frame:02d}\nenergy = {x[5]:.2f}")
    return []

anim = FuncAnimation(fig, update, frames=N, interval=100, blit=False)

figs = Path("learning/figs")
figs.mkdir(parents=True, exist_ok=True)

update(0)
fig.savefig(figs / "nn_forward.png", dpi=120, bbox_inches="tight")
anim.save(figs / "nn_forward.gif", writer=PillowWriter(fps=10), dpi=100)
plt.close(fig)

print("saved:", figs / "nn_forward.gif", figs / "nn_forward.png")
print("network: input", n_in, "-> hidden", n_hid, "-> output", n_out)
print("params:", W1.size + b1.size + W2.size + b2.size)
