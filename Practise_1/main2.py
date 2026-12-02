import math

class QuadraticEquation:
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c
    def set_a(self, a: float):
        self.a = a
    def set_b(self, b: float):
        self.b = b
    def set_c(self, c: float):
        self.c = c

    def solve(self):
        if self.a == 0:
            if self.b == 0:
                return "Нет решений" if self.c != 0 else "Бесконечно много решений"
            return [-self.c / self.b]
        d = self.b ** 2 - 4 * self.a * self.c
        if d < 0:
            return "Корней нет"
        if d == 0:
            return [-self.b / (2 * self.a)]
        x1 = (-self.b + math.sqrt(d)) / (2 * self.a)
        x2 = (-self.b - math.sqrt(d)) / (2 * self.a)
        return [x1, x2]

    def display_info(self):
        print(f'{self.a}x^2 + {self.b}x + {self.c} = 0')
        print(f'Корни: {self.solve()}')


eq = QuadraticEquation(1, -3, 2)
eq.display_info()