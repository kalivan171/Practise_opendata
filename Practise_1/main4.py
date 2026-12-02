'''
Составить описание класса для объектов - векторов, задаваемых координатами концов в трехмерном пространстве. 
Обеспечить операции сложения и вычитания векторов с
получением нового вектора (суммы или разности), вычисления скалярного произведения
двух векторов, длины вектора, угла между векторами.
'''
import math

class Vector3D:
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def set_x(self, x: float):
        self.x = x

    def set_y(self, y: float):
        self.y = y

    def set_z(self, z: float):
        self.z = z

    def __add__(self, other):
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def length(self):
        return math.sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)

    def angle(self, other):
        cos = self.dot(other) / (self.length() * other.length())
        cos = max(-1, min(1, cos))
        return math.degrees(math.acos(cos))

    def display_info(self):
        print(f'({self.x}, {self.y}, {self.z})')


v1 = Vector3D(1, 2, 3)
v2 = Vector3D(4, 5, 6)

print("v1:")
v1.display_info()
print("v2:")
v2.display_info()

print("Сумма:")
(v1+v2).display_info()

print("Разность:")
(v1-v2).display_info()

print(f'Скалярное произведение: {v1.dot(v2)}')
print(f'Длина v1: {round(v1.length(), 3)}')
print(f'Угол между v1 и v2: {round(v1.angle(v2), 2)} градусов')