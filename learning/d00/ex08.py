from ex07 import Paramecium

p = Paramecium(0.0, 0.0)

with open("/tmp/paramecium_run.txt", "w", encoding="utf-8") as f:
    for i in range(10):
        p.step()
        f.write(f"{i} {p.x:.4f} {p.energy:.4f}\n")

with open("/tmp/paramecium_run.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(lines[0].strip())     # 第一行（strip 去掉末尾换行）
print(lines[-1].strip())    # 最后一行
print(len(lines))           # 应该是 10

assert len(lines) == 10
assert lines[0].startswith("0")
