def run_until_dead(energy, cost=0.7):
    steps = 0
    while energy > 0:
        energy -= cost
        steps += 1
    return steps, energy

steps1, e1 = run_until_dead(10.0)
steps2, e2 = run_until_dead(10.0, 0.5)
print(steps1, e1, steps2, e2)
assert e1 <= 0 and e2 <= 0
assert steps2 > steps1
