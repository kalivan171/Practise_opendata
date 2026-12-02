'''
Построить систему классов для описания плоских геометрических фигур: круг, квадрат, прямоугольник. 
Предусмотреть методы для создания объектов, перемещения на плоскости, изменения размеров и вычисления площади
'''
import math

class Figure:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def move(self, dx: float, dy: float):
        self.x += dx
        self.y += dy

    def area(self):
        raise NotImplementedError

    def resize(self, k: float):
        raise NotImplementedError

    def display_info(self):
        print(f'{self.__class__.__name__} в точке ({self.x}, {self.y})')


class Circle(Figure):
    def __init__(self, x: float, y: float, r: float):
        super().__init__(x, y)
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def resize(self, k: float):
        self.r *= k

    def display_info(self):
        super().display_info()
        print(f'Радиус: {self.r}, Площадь: {round(self.area(), 2)}')


class Square(Figure):
    def __init__(self, x: float, y: float, side: float):
        super().__init__(x, y)
        self.side = side

    def area(self):
        return self.side ** 2

    def resize(self, k: float):
        self.side *= k

    def display_info(self):
        super().display_info()
        print(f'Сторона: {self.side}, Площадь: {round(self.area(), 2)}')


class Rectangle(Figure):
    def __init__(self, x: float, y: float, w: float, h: float):
        super().__init__(x, y)
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def resize(self, k: float):
        self.w *= k
        self.h *= k

    def display_info(self):
        super().display_info()
        print(f'Ширина: {self.w}, Высота: {self.h}, Площадь: {round(self.area(), 2)}')


figures = [Circle(0, 0, 5), Square(1, 1, 4), Rectangle(2, 2, 3, 6)]

for f in figures:
    f.display_info()
    f.move(1, 2)
    f.resize(2)
    print("После перемещения и увеличения:")
    f.display_info()
    print("---")

    '''
1. Инкапсуляция — это принцип, при котором данные и методы, работающие с ними, объединяются внутри класса, 
а прямой доступ к внутреннему устройству закрывается: снаружи виден только публичный интерфейс. Нужна она для того, 
чтобы защитить данные от случайного изменения, иметь возможность менять внутреннюю реализацию, не ломая внешний код, 
и контролировать доступ — например, проверять корректность значений или логировать операции.

2. Наследование — это принцип, при котором новый класс перенимает атрибуты и методы уже существующего класса и может что-то добавить 
или переопределить. Нужно оно для того, чтобы не дублировать код, вынести общую логику в родителя, выразить отношение «является» 
(кот — это животное) и задать единый интерфейс для целой группы классов.

3. Полиморфизм — это принцип, при котором один и тот же интерфейс (метод или оператор) работает по-разному в зависимости от 
типа объекта. Нужен он для того, чтобы писать один код, который обслуживает разные типы, добавлять новые классы без 
переписывания уже существующего кода и работать с объектами через общий интерфейс, не проверяя каждый раз их конкретный тип.

4. Абстракция — это принцип, при котором выделяется общий контракт (что объект умеет) и скрываются детали 
реализации (как именно он это делает), так что клиент работает с абстракцией, не зная конкретного класса. 
Нужна она для того, чтобы упростить модель и думать о сути, а не о деталях, задать обязательный интерфейс для наследников и 
отделить контракт от реализации, чтобы менять реализацию независимо от клиента.
'''