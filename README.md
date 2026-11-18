# 数字草履虫 v0

以 2D 化学场为「世界」、小网络为「基因」、**生命内自我编辑 + 半写回**为双环的最小自存/自改系统。
目标不是造生命，而是回答一个问题：这么小的系统能不能表现出**主动**——自己发起、自己探索、自己修改。

- 计划书（冻结版）：[`docs/PLAN.md`](docs/PLAN.md)；原稿在 `~/codes/susu/.local-edit/数字草履虫-计划-送审版.md`
- 分工：**代码由作者本人编写**；本仓库脚手架只提供运行环境、参数模板、输出目录与记录模板。

## 环境

| 项 | 值 |
|---|---|
| Python | 3.12（虚拟环境 `.venv/`，不入库） |
| 依赖 | numpy / scipy / matplotlib / pytest，版本锁在 `requirements.txt` |
| 入口 | `source .venv/bin/activate`，或直接用 `make` 里的 `.venv/bin/python` |

## 快速开始

```bash
make setup    # 首次：创建 .venv + 安装依赖
make check    # 导入自检（numpy/scipy/matplotlib 版本）
make test     # pytest
```

## 目录

```
docs/PLAN.md   计划书冻结版（里程碑 M0–M5、预注册指标、纪律）
docs/学习路线.md 14 天课程表（L1–L8，对应 PLAN 附录 A5）
learning/      每天的练习单（day01.md …）与练习脚本/图
configs/       参数模板（v0.json；可调参数集中在此，不写死在代码里）
paramecium/    包本体——代码从这里开始写
tests/         pytest
runs/          实验输出（默认 .gitignore；留档的实验把摘要/图放 docs/results/）
NOTES.md       实验记录：冻结选择、卡点、每周复盘
```

## 起步顺序（对应 PLAN 附录 C）

0. **零基础先做** `learning/day01.md` 的 10 个练习（1–2 天，课程表见 `docs/学习路线.md`）
1. `world.py`：化学场演化 + 源耗尽（先写 `assert not np.isnan(...)` 这类检查点）
2. `body.py`：连续位置/朝向 + 双线性采样 + 撞墙反射
3. `genome.py`：7→8→5 前向传播，先只打印「基因改了什么」
4. `logging.py`：每步一行 JSONL，能按种子复现
5. 出两张图：场快照 + 轨迹

**一次只加一个功能**，加完先跑起来看一眼结果，再继续；每个功能一次 `git commit`（中文说明「做了什么 + 为什么」）。

## Git

- 分支 `main`，尚无远程仓库：`git remote add origin <url>` 后 `git push -u origin main`
- `runs/` 默认不入库；大文件/日志不要提交
