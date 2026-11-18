energy = 10.0
steps_while = 0

while energy > 0:
    energy -= 0.7
    steps_while += 1
    print(f"{steps_while:2d},{energy:6.2f}")
print("死了，共", steps_while, "步")
#重置
energy = 10.0
steps_for= 0
for i in range(100):
    energy -= 0.7
    steps_for += 1

    print(f"{steps_for:2d},{energy:6.2f}")
    if energy <= 0:
        print("死了，共", steps_for,"步") 
        break

assert steps_for == steps_while, f"不一致:{steps_for=}vs{steps_while=}"
