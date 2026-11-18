def energy_after(energy, cost):
    """返回一步消耗后的能量：energy_before - cost"""
    return energy - cost

def is_alive(energy):
    """判活条件：energy > 0"""
    return energy > 0

def clamp(value, lo, hi):
    """把值限制在 [lo, hi]：越界取边界，否则原样返回。"""
    return min(max(lo,value),hi)

def one_step(energy, speed, turn, absorb=0.0, alpha=1.0, beta=0.1, gamma=0.1, delta=0.01):
    # E' = E + alpha·absorb - beta·speed² - gamma·|turn| - delta
    energy_after = energy + alpha * absorb - beta * speed * speed - gamma * abs(turn) - delta
    return energy_after

energy = 10.0
for i in range(100):
    energy = one_step(energy, 0.5, 0.1, 0.0)
    if i % 10 == 0:
        print(i, round(energy, 3))

assert energy_after(10.0, 1.5) == 8.5
assert energy_after(0.5, 1.0) == -0.5
print(energy_after(10.0, 1.5))

assert is_alive(0.1) is True
assert is_alive(0.0) is False          # 边界：0 必须死
assert is_alive(-1.0) is False
assert is_alive(1e-9) is True          # 微小正数仍算活

assert clamp(15.0, 0.0, 10.0) == 10.0    # 超上限
assert clamp(-3.0, 0.0, 10.0) == 0.0     # 低于下限
assert clamp(5.0, 0.0, 10.0) == 5.0      # 区间内
assert clamp(10.0, 0.0, 10.0) == 10.0    # 正好等于上界 → 原样

assert one_step(10.0, 1.0, 0.0, absorb=2.0) > 10.0      # 进食超过消耗 → 回能
assert 0.0 <= one_step(10.0, 0.0, 0.0, absorb=0.0) < 10.0   # 不动也在掉（delta）
