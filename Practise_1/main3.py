'''
Составить описание класса для представления комплексных чисел. Обеспечить выполнение операций сложения,
вычитания и умножения комплексных чисел. комплЕксные числа
Перегрузка через dinder-методы нужна для того, чтобы один и тот же оператор или метод можно было использовать с разными типами 
и в разных ситуациях, не придумывая каждый раз новое имя.
'''
class Complex:
    def __init__(self, re: float, im: float):
        self.re = re
        self.im = im

    def set_re(self, re: float):
        self.re = re

    def set_im(self, im: float):
        self.im = im

    def __add__(self, other):
        return Complex(self.re + other.re, self.im + other.im)

    def __sub__(self, other):
        return Complex(self.re - other.re, self.im - other.im)

    def __mul__(self, other):
        return Complex(self.re * other.re - self.im * other.im,
                       self.re * other.im + self.im * other.re)

    def display_info(self):
        sign = "+" if self.im >= 0 else "-"
        print(f'{self.re} {sign} {abs(self.im)}i')


a = Complex(2, 3)
b = Complex(1, -4)

print("a:")
a.display_info()
print("b:")
b.display_info()

print("Сумма:")
(a + b).display_info()

print("Разность:")
(a - b).display_info()

print("Произведение:")
(a * b).display_info()
