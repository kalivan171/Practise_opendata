class Account:
    def __init__(self, surname: str, bill: int, percent: float, date: str, summa_rub: int, summa_usd: int):
        self.surname = surname
        self.bill = bill
        self.percent = percent
        self.date = date
        self.summa_rub = summa_rub
        self.summa_usd = summa_usd

    def change_owner(self, new_owner: str):
        self.surname = new_owner

    def withdraw(self, amount: int):
        if amount > self.summa_rub:
            print("Недостаточно средств")
        else:
            self.summa_rub -= amount

    def deposit(self, amount: int):
        self.summa_rub += amount

    def add_percent(self):
        self.summa_rub += (self.summa_rub * (self.percent / 100))
        self.summa_usd += (self.summa_usd * (self.percent / 100))

    def convert_dollar(self, amount: int, ratio: int):
        self.withdraw(amount)
        self.summa_usd += (amount / ratio)

    def display_info(self):
        print(f'Владелец: {self.surname}')
        print(f'Номер счета: {self.bill}')
        print(f'Процентная ставка: {self.percent}')
        print(f'Дата открытия: {self.date}')
        print(f'Счет рубли: {self.summa_rub}')
        print(f'Счет доллары: {self.summa_usd}')

acc_1 = Account('Георгий', 1, 13.5, "02.12.2026", 15000, 100)

acc_1.display_info()