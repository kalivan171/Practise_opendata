'''
8. Разработать класс Student. Класс должен содержать поля для хранения данных:
id, Фамилия, Имя, Отчество, Дата рождения, Адрес, Телефон, Факультет, Курс, Группа, Средний балл. Класс должен 
содержать конструкторы, методы для работы с полями
класса и метод для вычисления величины стипендии в зависимости от среднего балла.
Создать массив объектов. Вывести:
a) список студентов заданного факультета;
b) списки студентов для каждого факультета и курса;
c) список студентов, родившихся после заданного года;
d) список учебной группы.
Предусмотреть возможность импорта и экспорта данных в файл в формате json.
'''
import json

class Student:
    def __init__(self, id: int, surname: str, name: str, patronymic: str,
                 birth_date: str, address: str, phone: str,
                 faculty: str, course: int, group: str, avg_mark: float):
        self.id = id
        self.surname = surname
        self.name = name
        self.patronymic = patronymic
        self.birth_date = birth_date
        self.address = address
        self.phone = phone
        self.faculty = faculty
        self.course = course
        self.group = group
        self.avg_mark = avg_mark

    def get_birth_year(self):
        return int(self.birth_date.split("-")[0])

    def scholarship(self):
        if self.avg_mark == 5:
            return 6000
        elif self.avg_mark >= 4:
            return 4000
        elif self.avg_mark >= 3:
            return 2000
        return 0

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(d):
        return Student(**d)

    def display_info(self):
        print(f'{self.surname} {self.name} {self.patronymic}, '
              f'фак-т {self.faculty}, курс {self.course}, гр. {self.group}, '
              f'средний балл {self.avg_mark}, стипендия {self.scholarship()} руб.')

def save_to_json(students, filename: str):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in students], f, ensure_ascii=False, indent=2)

def load_from_json(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Student.from_dict(d) for d in data]

students = [
    Student(1, "Иванов", "Иван", "Иванович", "2003-05-10", "ул. Ленина 1", "111",
            "ИТ", 2, "ИТ-21", 4.5),
    Student(2, "Петров", "Петр", "Петрович", "2002-03-15", "ул. Мира 2", "222",
            "ИТ", 3, "ИТ-31", 5.0),
    Student(3, "Сидорова", "Анна", "Сергеевна", "2004-07-20", "ул. Гагарина 3", "333",
            "Экономика", 1, "ЭК-11", 3.7),
    Student(4, "Кузнецов", "Олег", "Игоревич", "2001-11-05", "ул. Пушкина 4", "444",
            "ИТ", 4, "ИТ-41", 2.8),
    Student(5, "Смирнова", "Мария", "Андреевна", "2003-09-12", "ул. Чехова 5", "555",
            "Экономика", 2, "ЭК-21", 4.2),
]

print("=== Студенты факультета 'ИТ' ===")
for s in students:
    if s.faculty == "ИТ":
        s.display_info()

print("\n=== Списки студентов по факультетам и курсам ===")
groups = {}
for s in students:
    groups.setdefault((s.faculty, s.course), []).append(s)

for (fac, course), lst in sorted(groups.items()):
    print(f'\nФакультет {fac}, курс {course}:')
    for s in lst:
        s.display_info()

print("\n=== Студенты, родившиеся после 2002 года ===")
for s in students:
    if s.get_birth_year() > 2002:
        s.display_info()

print("\n=== Список группы 'ИТ-31' ===")
for s in students:
    if s.group == "ИТ-31":
        s.display_info()

save_to_json(students, "students.json")
loaded = load_from_json("students.json")

print("\n=== Загружено из JSON ===")
for s in loaded:
    s.display_info()