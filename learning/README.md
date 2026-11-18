# learning —— 前 14 天的练习

课程表见 `../docs/学习路线.md`，练习单在 `day00.md`（Python 基础）、`day01.md`（数组即世界）……

- 脚本自己写：`learning/dNN/exNN_*.py`
- 图统一存 `learning/figs/dNN_exNN_*.png`（提交进 git，作为留档证据）
- 每课做完提交一次：`git add -A && git commit -m "learn(d01): 完成数组与扩散热身"`
- 卡住 1 小时就停：把「现象 + 报错 + 试过什么」写进 `NOTES.md`，来问
- 练习里的「验收」就是最低标准：`assert` 过 + 图对 = 通过

> 无显示环境存图报 `couldn't connect to display: :0` 时，在脚本最前面加
> `import matplotlib; matplotlib.use("Agg")`（必须在 `import matplotlib.pyplot` 之前）。
