class Paramecium:
    def __init__(self, x, y, energy = 10.0):
        self.x = x
        self.y = y
        self.energy = energy

    def step(self, dx = 0.1, cost = 0.05):
        self.x += dx
        self.energy -= cost

    def is_alive(self):
        return self.energy > 0

    def __repr__(self):
        return f"Paramecium(x={self.x:.2f}, y={self.y:.2f}, E={self.energy:.2f})"

p = Paramecium(0.0, 0.0)
for i in range(10):
    p.step()
assert abs(p.x - 1.0) < 1e-9
assert abs(p.energy - 9.5) < 1e-9
assert p.is_alive()
print(p)                     # Paramecium(x=1.00, y=0.00, E=9.50)
