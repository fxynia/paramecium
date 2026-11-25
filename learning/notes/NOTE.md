> 已汇总到项目根 `NOTES.md`（2026-11-25）。以后学习期的结论统一记在根 `NOTES.md`，本文件只保留 0.9 的原始记录。

## 卡点记录

### 报错积累
- NameError: `print(nope)` —— 变量没定义，改成已定义的名字
- TypeError: `"3" + 3` —— str 和 int 不能直接加，用 f-string
- IndexError: `[1,2,3][99]` —— 下标越界，最大是 2
- KeyError: `{"a":1}["b"]` —— 字典没有 'b' 这个键
