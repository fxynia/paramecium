config = {"name":"testzero", "dt":0.1, "sources": 8}

print(config["name"])
config["dt"]= 0.05
print("dt" in  config)
for k,v in config.items():
    print(k,"=",v)
print(len(config))

print(config.get("grid", "无"))    # 键不存在 → 无
print(config.get("name"))          # 键存在 → testzero
#print(config["grid"])              # ← 猜：会怎样？
