'''
Реализовать класс для работы с паролями пользователей. Класс должен позволять
генерировать безопасный пароль и осуществлять проверку пароля на безопасность. Безопасным будем считать такой пароль, 
который содержит не меньше 10 символов, среди
которых обязательно должны быть строчные и прописные буквы латинского алфавита и
цифры.
'''
import random
import string

class PasswordManager:
    def __init__(self):
        self.lower = string.ascii_lowercase
        self.upper = string.ascii_uppercase
        self.digits = string.digits

    def generate(self, length: int = 12):
        if length < 10:
            length = 10
        chars = self.lower + self.upper + self.digits
        password = [
            random.choice(self.lower),
            random.choice(self.upper),
            random.choice(self.digits),
        ]
        password += [random.choice(chars) for _ in range(length - 3)]
        random.shuffle(password)
        return "".join(password)

    def is_secure(self, password: str):
        if len(password) < 10:
            return False
        has_lower = any(c in self.lower for c in password)
        has_upper = any(c in self.upper for c in password)
        has_digit = any(c in self.digits for c in password)
        return has_lower and has_upper and has_digit


pm = PasswordManager()

pwd = pm.generate(14)
print(f'Сгенерированный пароль: {pwd}')
print(f'Безопасен: {pm.is_secure(pwd)}')
#проверка других паролей
print(f'Проверка "abc": {pm.is_secure("abc")}')
print(f'Проверка "Abcdef1234": {pm.is_secure("abcdef1234")}')
print(f'Проверка на "Abcdef12345": {pm.is_secure("Abcdef12345")}')