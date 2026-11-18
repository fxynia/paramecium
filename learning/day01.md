# 第 1 课：数组即世界（L1，第 1–2 天）

> **本课要建立的直觉**：世界就是一个 128×128 的浮点数组；「源」「扩散」「噪声」都只是对这个数组做运算。
> 之后的场、虫、基因，全是在这个直觉上叠层。
>
> 全部练习脚本你自己写（别复制任何现成代码）；我只给要求、提示和验收。图存 `learning/figs/`。

## 0. 先想清楚「世界的坐标」

- 数组 `c` 形状 `(128, 128)`，下标是 `c[iy, ix]`：**行 = y，列 = x**
- 物理尺寸 `size = [64.0, 64.0]` → 每格 `dx = 64/128 = 0.5`
- 画图一律 `origin="lower"`，否则 y 轴上下颠倒，以后看轨迹会得出错误结论
- 今天的脚本每支都要么 `savefig`、要么打印 `assert`/数值——**没有输出的「成功」不算成功**

## 1. 环境小抄

```bash
cd ~/codes/paramecium && source .venv/bin/activate
python learning/d01/ex01_field.py
```

- 存图：脚本第一行 `import matplotlib; matplotlib.use("Agg")`（必须在 `import matplotlib.pyplot` 之前）；
  想弹窗看图就不写这行。本机默认后端是 tkagg，在无显示环境会报 `couldn't connect to display: :0`。
- 图命名：`learning/figs/d01_ex01_field.png`

---

## ex01 — 造场、放源、看图

**做**：建一个 128×128 的全零浮点数组；在 (32, 32)（格坐标）放一个高斯源，σ = 2.0 格、峰值 1.0；
用 `imshow(origin="lower")` 画出来并存图；打印 `shape`、`dtype`、`max`、`sum`。

**验收**：图中心有亮斑、四周全黑；`shape == (128,128)`；`max ≈ 1.0`；`sum` 是有限正数。
**提示**：`np.meshgrid(ix, iy)` 或广播；`np.exp(-((x-x0)**2 + (y-y0)**2) / (2*sigma**2))`；
`np.zeros((128,128), dtype=float)`。把 `(x0, y0)` 换成 (96, 32) 再画一张，确认你会控制位置。

## ex02 — 切片：视图还是拷贝

**做**：取中心 32×32 子块 `sub = c[48:80, 48:80]`；打印 `np.shares_memory(sub, c)`；
把 `sub` 某个元素改成 9.0，检查 `c` 对应元素有没有变；再用 `sub2 = sub.copy()` 重复一遍。

**验收**：能一句话说清「什么时候改子块会改到原数组」；把这句话写进 `NOTES.md`。
**提示**：视图共享内存，`copy()` 不共享；`sub[0,0] = 9.0` 之后看 `c[48,48]`。

## ex03 — 广播：形状怎么对齐

**做**：造 `row = np.arange(128, dtype=float)`（形状 `(128,)`）和 `col = row.reshape(128, 1)`（形状 `(128,1)`）；
分别算 `c + row` 和 `c + col`，打印两个结果的形状；再算 `c.mean(axis=0)` 和 `c.mean(axis=1)` 的形状。

**验收**：能说出 `axis=0` 是「沿哪个方向压扁」、得到的是长度多少的向量；在第 32 列和第 32 行各放一个亮点，用切片 `c[32, :]` 和 `c[:, 32]` 打印峰值位置验证你的理解。

## ex04 — 布尔掩码：按值找格子

**做**：先造一个带噪声的场（见 ex05 的做法）；`mask = c > 0.5`；统计 `mask.sum()`；
把掩码区域置零 `c[mask] = 0`；再打印置零后 `c[mask]` 的最大值（应该为 0 或空）。

**验收**：`assert (c[mask] == 0).all()` 通过（注意 `mask` 是独立的布尔数组，不会随 `c` 变化）；
把 `mask` 单独 `imshow` 存一张黑白图。

## ex05 — 带种子的随机：可复现

**做**：`rng = np.random.default_rng(seed)`，`noise = rng.normal(0, 0.05, size=(128,128))`；
同一个种子连续生成两次，`np.array_equal` 比较；换种子再比；把噪声加到 ex01 的场上存图。

**验收**：同种子两次**逐元素相等**；不同种子不相等。打印一句话：「种子只决定第几个随机数开始」。

## ex06 — `np.roll` 与一个扩散步

**做**：用 `np.roll` 写 5 点拉普拉斯：

```text
lap = roll(c, +1, axis=0) + roll(c, -1, axis=0) + roll(c, +1, axis=1) + roll(c, -1, axis=1) - 4*c
```

做一步显式欧拉：`c_new = c + (D * dt / dx**2) * lap`，`D=0.05, dt=0.1, dx=0.5`；存图。

**验收**：
- `abs(c_new.sum() - c.sum()) < 1e-9`（总质量守恒）
- 把系数 `D*dt/dx**2` 改成 `0.3` 再跑一次，记录你看到的现象（出现负值/振荡？写进 `NOTES.md`）
- 用一句话解释为什么要求 `D·dt/dx² ≤ 0.25`

**提示**：`np.roll` 是循环边界（左边滚到右边），今天先用它；L2 会换成真正的反射边界。

## ex07 — 封装：函数 + 类

**做**：把 ex06 拆成 `def laplacian(c):` 和一个类：

```text
class Field:
    def __init__(self, n=128, dx=0.5, dt=0.1, D=0.05)
    def step(self)   # 往前走一步
```

**验收**：同一初始场、同一 `step` 序列，**类版本和脚本版本结果 `np.allclose`**；
类的属性里能看到 `n / dx / dt / D`（以后参数从 config 读，不写死）。

## ex08 — 读配置：JSON

**做**：用 `json.load` 读 `configs/v0.json`；打印 `world.grid`、`world.diffusion_D`、`len(world.sources)` 相关字段；
把 `world.grid` 改成 64，**另存**到 `/tmp/tmp_config.json`（不要改原文件）。

**验收**：原文件内容没变（比对修改前后）；读出来的键名和 JSON 里一致。

## ex09 — 读 traceback（今天最值钱的一课）

**做**：故意写 `c[128, 128]` 触发越界，完整读一遍报错，然后**只做三件事**：
把最后一行抄进 `NOTES.md`，标出「哪一行 / 什么错 / 什么值」；再给数组加检查点：

```text
assert c.shape == (128, 128)
```

**验收**：`NOTES.md` 里有一条卡点记录，含报错原文与你的定位；
把检查点加到 ex01 和 ex06 里，重跑确认仍通过。

## ex10 — 向量与角度（给 L3 的身体铺路）

**做**：θ = 0.3 rad → 方向向量 `d = (cos θ, sin θ)`；自己写两个函数：

```text
angle(a, b)      # 返回两向量的夹角，范围 (-π, π]
wrap(theta)      # 把任意角度折回 (-π, π]
```

**验收**：`angle(d, d) == 0`、`abs(angle(d, -d)) ≈ π`、`angle(d, 旋转 90° 的 d) ≈ ±π/2`；
`wrap(7.0)` 落在 (-π, π] 内。
**提示**：不要用 `arccos(dot)`（数值不稳、还要自己判符号），用 `atan2(cross, dot)`；
二维叉积是 `a[0]*b[1] - a[1]*b[0]`。

---

## 今天的节奏建议

- **第 1 天**：ex01 → ex05（造场、切片、广播、掩码、随机）
- **第 2 天**：ex06 → ex10（扩散、封装、配置、报错、角度）
- 每完成 2–3 个提交一次：`git add -A && git commit -m "learn(d01): ex01–03 数组与切片"`
- 交作业时贴：脚本能跑通的截图/终端输出 + 图 + 「我原来以为…结果发现…」一句

## 常见坑（踩到先看这里）

| 现象 | 原因 |
|---|---|
| 图上下颠倒 | `imshow` 没写 `origin="lower"` |
| `couldn't connect to display: :0` | 无显示环境，脚本开头 `matplotlib.use("Agg")` |
| 改了子块原数组也变了 | 切片是视图；要隔离就 `.copy()` |
| `c += lap * k` 和 `c = c + lap * k` 结果不同 | 前者原地改（可能改到视图），后者新建数组 |
| 同种子结果不同 | 用了全局 `np.random` 而不是 `rng = np.random.default_rng(seed)` |
| `np.zeros` 全是 0，除法后出现 nan | 先检查分母/加检查点 `assert not np.isnan(...).any()` |
