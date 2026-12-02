'''
Магазин реализует доставку товаров. Составить описание иерархии классов, описывающей некоторые товары. 
Реализовать класс, позволяющий формировать группы товаров с возможностью вычисления стоимости всей группы.
'''
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def cost(self):
        return self.price

    def display_info(self):
        print(f'{self.name} — {self.price} руб.')


class Food(Product):
    def __init__(self, name: str, price: float, weight: float):
        super().__init__(name, price)
        self.weight = weight

    def cost(self):
        return self.price * self.weight

    def display_info(self):
        print(f'Продукт: {self.name}, {self.price} руб/кг, вес {self.weight} кг, стоимость {self.cost()} руб.')


class Electronics(Product):
    def __init__(self, name: str, price: float, warranty: int):
        super().__init__(name, price)
        self.warranty = warranty

    def display_info(self):
        print(f'Электроника: {self.name}, {self.price} руб., гарантия {self.warranty} мес.')


class Clothing(Product):
    def __init__(self, name: str, price: float, size: str):
        super().__init__(name, price)
        self.size = size

    def display_info(self):
        print(f'Одежда: {self.name}, {self.price} руб., размер {self.size}')


class ProductGroup:
    def __init__(self):
        self.items = []

    def add(self, product: Product):
        self.items.append(product)

    def total_cost(self):
        return sum(p.cost() for p in self.items)

    def display_info(self):
        for p in self.items:
            p.display_info()
        print(f'Итого: {self.total_cost()} руб.')


group = ProductGroup()
group.add(Food("Яблоки", 100, 2.5))
group.add(Electronics("Телефон", 30000, 12))
group.add(Clothing("Футболка", 1500, "L"))
group.display_info()