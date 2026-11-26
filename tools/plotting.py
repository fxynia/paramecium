"""通用绘图工具：把数组/曲线存成 PNG（Agg 后端，无显示环境也能用）。

用法：
    from tools.plotting import save_field, save_curve
    save_field(c, "learning/figs/field.png", extent=[0, 64, 0, 64], title="浓度场")
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_field(
    data,
    path,
    *,
    extent=None,
    cmap="viridis",
    vmin=None,
    vmax=None,
    colorbar=True,
    label="c",
    title=None,
    xlabel="x",
    ylabel="y",
    figsize=(5, 5),
    dpi=120,
    interpolation="nearest",
    close=True,
):
    """把二维数组存成图片。

    data        二维数组（任意尺寸）
    path        输出路径；父目录不存在会自动创建
    extent      [xmin, xmax, ymin, ymax] 物理坐标；None 时坐标轴用格号
    vmin/vmax   色标范围；多张图要对比时务必固定成同一个范围，否则颜色不可比
    cmap        色图：viridis（数值）、gray（形状）、hot（强度）
    colorbar    是否画色标
    label       色标标题
    title       图标题
    close       保存后关闭 figure（画很多图时避免内存累积）

    返回实际写入的 Path。
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=figsize)
    im = ax.imshow(
        data,
        origin="lower",
        cmap=cmap,
        vmin=vmin,
        vmax=vmax,
        extent=extent,
        interpolation=interpolation,
    )
    if colorbar:
        cb = fig.colorbar(im, ax=ax)
        if label:
            cb.set_label(label)
    if title:
        ax.set_title(title)
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)

    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    if close:
        plt.close(fig)
    return path


def save_curve(
    x,
    y,
    path,
    *,
    title=None,
    xlabel="x",
    ylabel="y",
    figsize=(6, 4),
    dpi=120,
    close=True,
    **plot_kw,
):
    """把一维曲线存成图片（y 可以是多条：传 2D 数组时每列一条）。

    plot_kw 直接传给 ax.plot，例如 marker="o", linewidth=1, label="energy"。
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(x, y, **plot_kw)
    if title:
        ax.set_title(title)
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)

    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    if close:
        plt.close(fig)
    return path
