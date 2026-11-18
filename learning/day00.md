# 第 0 课：Python 语言基础（L0，开工前 0.5–1 天）

> 这一课**不碰 numpy、不碰草履虫项目**。目标：能读懂并写出 20 行以内的小脚本。
> 分两半：上半场 = 运行 / 变量 / 容器 / 分支循环；下半场 = 函数 / 类 / 文件 / 报错。
> 练习脚本放 `learning/d00/`，自己写；例子可以照着敲一遍再改。

---

# 上半场

## A1 怎么运行 Python

- **脚本**：写进 `x.py`，终端 `python x.py`，从头到尾跑一遍（项目里都是这种）
- **REPL**：终端敲 `python`，一行一行试语法；`exit()` 退出（试语法用，不保存）
- 三个小工具：`print()` 看值、`type()` 看类型、`#` 写注释（注释不执行）

```python
print("hello")
print(1 + 2)
print(type(3.0))
```

## A2 变量与类型

变量就是**名字贴在值上**；重新赋值 = 换一张贴纸。四种最常用：

| 类型 | 写法 | 例子 |
|---|---|---|
| 整数 `int` | 不带小数点 | `n = 128` |
| 浮点 `float` | 带小数点 | `energy = 10.0` |
| 字符串 `str` | 引号包起来 | `name = "草履虫"` |
| 布尔 `bool` | `True` / `False` | `alive = True` |

- 运算：`+ - * / // % **`；注意 `/` 结果总是 float，`//` 是整除
- 打印带值：`print(f"能量 {energy:.2f}")`（f-string，`.2f` = 两位小数）
- 类型不会自动变：`1 + 2.0` 得 float；`"1" + 1` 会报错（字符串和数字不能加）

```python
energy = 10.0
energy = energy - 0.5
print(f"能量 {energy}")        # 9.5
print(type(energy))            # <class 'float'>
```

## A3 容器：list / dict / tuple

**list（列表）**：有序、可改，下标从 **0** 开始

```python
positions = [(0.0, 0.0), (0.5, 0.0), (1.0, 0.0)]   # 轨迹就是这种
positions.append((1.5, 0.0))   # 尾部加一个
print(len(positions))          # 4
print(positions[0])            # 第一个 (0.0, 0.0)
print(positions[-1])           # 最后一个
print(positions[1:3])          # 切片：下标 1 和 2（含头不含尾）
```

**dict（字典）**：键 → 值，按键取名

```python
config = {"grid": 128, "dt": 0.1, "sources": 8}
print(config["grid"])              # 128
config["dt"] = 0.05                # 改值
print(config.get("name", "无"))    # 键不存在时给默认值，不报错
for k, v in config.items():        # 遍历键和值
    print(k, "=", v)
```

**tuple（元组）**：不可改，(x, y) 这种坐标用它最合适。

> list 里放 tuple、dict 里放 list 都可以任意嵌套；项目里的「基因快照」「配置」都是这么组出来的。

## A4 分支与循环

```python
if energy <= 0:
    print("死了")
elif energy < 5:
    print("饿了")
else:
    print("还好")
```

- **缩进就是代码块**（4 个空格，Python 靠缩进分层，不能乱）
- `for` 遍历序列；`range(n)` 产生 0..n-1；`while` 条件真就一直跑
- 要下标就用 `enumerate`

```python
for i in range(3):
    print(i)

while energy > 0:
    energy -= 0.7
    print(f"能量 {energy:.2f}")

for i, p in enumerate(positions):
    print(i, p)
```

### 上半场练习（`learning/d00/`）

| # | 练习 | 验收 |
|---|---|---|
| 0.1 | 定义 `name`、`energy=10.0`、`alive=True`；用 f-string 打印「名字：X，能量：10.00，存活：True」；打印每个变量的 `type`；把 energy 改成整数再打印类型 | 两行类型不同 |
| 0.2 | 轨迹列表从 `[(0,0)]` 开始，追加 3 个点；打印长度、第一个、最后一个、前两个（切片）；用 for 打印全部 | 输出与预期一致 |
| 0.3 | `config = {"grid":128,"dt":0.1,"sources":8}`：打印 grid、把 dt 改成 0.05、遍历 `items()`、用 `get()` 读一个不存在的键 | 不报错，4 行以上输出 |
| 0.4 | 能量 10.0，每步 -0.7，`while` 打印步数和能量，≤0 打印「死了，共 N 步」；再用 `for + break` 重写一遍 | 两种写法步数一致（用 `assert` 比较） |

---

# 下半场

## B5 函数

- `def 名字(参数):` + `return`；函数只做一件事
- 参数可以给默认值；`return` 之后函数就结束

```python
def energy_after(energy, cost):
    return energy - cost

def is_alive(energy):
    return energy > 0
```

## B6 类

「对象 = 一堆数据 + 能对它做的事」。项目里的 `Field`（场）、`Paramecium`（虫）都会长这样。

```python
class Paramecium:
    def __init__(self, x, y, energy=10.0):   # 创建对象时自动调用
        self.x = x
        self.y = y
        self.energy = energy

    def step(self, dx=0.1, cost=0.05):
        self.x += dx
        self.energy -= cost

p = Paramecium(0.0, 0.0)
p.step()
print(p.x, p.energy)     # 0.1 9.95
```

- `self` 就是「这个对象自己」；`__init__` 里给对象挂属性
- 类里的函数叫「方法」，第一个参数固定是 `self`

## B7 文件读写

```python
with open("/tmp/note.txt", "w", encoding="utf-8") as f:   # w=清空重写
    f.write("hello\n")

with open("/tmp/note.txt", "a", encoding="utf-8") as f:   # a=追加
    f.write("second line\n")

with open("/tmp/note.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
print(len(lines), lines[0])
```

> `with` 会自动关文件；工程里日志就是**每步追加一行**（以后 JSONL 同理）。

## B8 报错怎么读

Traceback 从**最后一行**往回看：

```text
Traceback (most recent call last):
  File "x.py", line 7, in <module>
    print(config["name"])
          ~~~~~~^^^^^^^^
KeyError: 'name'
```

三件事：① 最下面的错误类型 + 信息（`KeyError: 'name'`）② 往上找**第一个你自己的文件**和行号（`x.py:7`）③ `^` 指到出错的位置。

常见错误：`NameError`（名字打错/没定义）、`TypeError`（类型不匹配，如 `"1" + 1`）、
`IndexError`（下标越界，如 `positions[99]`）、`KeyError`（字典没这个键）、`IndentationError`（缩进不对）。

### 下半场练习（`learning/d00/`）

| # | 练习 | 验收 |
|---|---|---|
| 0.5 | 写 `energy_after(e, cost)`、`is_alive(e)`、`clamp(e, lo, hi)` | `assert energy_after(10, 1.5) == 8.5` 等通过 |
| 0.6 | 写 `one_step(energy, speed, turn)`：`E += alpha·absorb - beta·v² - gamma·|turn| - delta`（参数传进去）；循环 100 步 | 无吸收时能量单调下降 |
| 0.7 | `class Paramecium`：`__init__(x, y, energy)`、`step(dx, cost)`；跑 10 步 | `assert` 位置 = 初始 + 10·dx、能量 = 初始 - 10·cost |
| 0.8 | 把 0.7 的 10 步写成一行一步到 `/tmp/run.txt`，再读回来 | 行数 10；读回与写入一致 |
| 0.9 | 故意触发 `NameError` / `TypeError` / `IndexError` / `KeyError` 各一次，抄最后一行到 `../NOTES.md`，再修掉 | NOTES 四条，每条写明「哪行 / 什么错 / 什么值」 |

## 过关标准

- 能不看笔记写：列表增删取、字典读写、`for`/`while`、`def` + `return`、一个最简单的类
- 看到报错能说出「哪行 / 什么错 / 什么值」
- 写完每个练习都 `python learning/d00/exNN_xxx.py` 真跑一遍（看输出，不是看代码觉得对）

## 常见坑

| 现象 | 原因 |
|---|---|
| `IndentationError` | 缩进不齐（统一 4 空格，别混 Tab） |
| 改了函数里的变量，外面没变 | 函数里赋值的是局部变量；要返回出去 |
| `TypeError: can only concatenate str` | 字符串拼数字，用 f-string |
| 循环跑不完 | `while` 忘了更新条件变量（死循环，Ctrl+C 停） |
| 下标从 1 数 | Python 下标从 0 开始 |
