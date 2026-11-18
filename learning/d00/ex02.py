positions = [(0.0,0.0),(0.5,0.0),(1.0,0.0)]
positions.append((1.5,0.0))

print("长度为：",len(positions))
print("第一个为：",positions[0])
print("最后一个为：",positions[-1])
print(positions[1:3])

for i,p in enumerate(positions):
    print(i,p)

