class Musician:
    def __init__(self, name="Невідомий виконавець", fee=0, age=0):
        self.name = name
        self.fee = fee
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def fee(self):
        return self.__fee

    @fee.setter
    def fee(self, fee):
        if fee < 0:
            raise ValueError("Гонорар не може бути від'ємним")
        self.__fee = fee

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if age < 0:
            raise ValueError("Вік не може бути від'ємним")
        self.__age = age

    def __str__(self):
        return f"{self.__name} (вік: {self.__age}, гонорар: {self.__fee:,} грн)"

    def __repr__(self):
        return (
            f"Musician(name={self.__name!r}, "
            f"fee={self.__fee!r}, age={self.__age!r})"
        )


class MusicFestival:
    def __init__(self, budget=0, musicians=None):
        if budget < 0:
            raise ValueError("Бюджет не може бути від'ємним")

        self.__budget = budget
        self.__musicians = []

        for musician in musicians or []:
            self.add_musician(musician)

    @property
    def budget(self):
        return self.__budget

    @budget.setter
    def budget(self, budget):
        if budget < 0:
            raise ValueError("Бюджет не може бути від'ємним")
        if budget < self.get_total_fees():
            raise ValueError("Гонорар перевищує бюджет")
        self.__budget = budget

    @property
    def musicians(self):
        return self.__musicians.copy()

    def get_total_fees(self):
        return sum(musician.fee for musician in self.__musicians)

    def get_remaining_budget(self):
        return self.__budget - self.get_total_fees()

    def add_musician(self, musician):
        if not isinstance(musician, Musician):
            raise TypeError("До фестивалю можна додавати лише об'єкти Musician")

        if musician.fee > self.get_remaining_budget():
            print(
                f"Не додано {musician.name}: "
                "не вистачає бюджету."
            )
            return False

        self.__musicians.append(musician)
        print(f"Додано виконавця: {musician.name}")
        return True

    def remove_musician(self, name):
        for musician in self.__musicians.copy():
            if musician.name == name:
                self.__musicians.remove(musician)
                print(f"Видалено виконавця: {name}")
                return True

        print(f"Виконавця {name} у списку немає.")
        return False

    def __str__(self):
        names = ", ".join(
            musician.name for musician in self.__musicians
        ) or "поки немає"

        return (
            f"Музичний фестиваль: бюджет {self.__budget:,} грн; "
            f"витрачено {self.get_total_fees():,} грн; "
            f"залишок {self.get_remaining_budget():,} грн; "
            f"виконавці: {names}"
        )

    def __repr__(self):
        return (
            f"MusicFestival(budget={self.__budget!r}, "
            f"musicians={self.__musicians!r})"
        )


def main():
    musicians = [
        Musician("Океан Ельзи", 500000, 30),
        Musician("The Hardkiss", 300000, 15),
        Musician("Без Обмежень", 250000, 20),
        Musician("Молодий гурт", 100000, 5),
    ]

    festival = MusicFestival(900000, musicians)

    print("\nСтан фестивалю після створення:")
    print(festival)

    print("\nДетальна інформація про запрошених виконавців:")
    for musician in festival.musicians:
        print(musician)

    festival.add_musician(
        Musician("Новий виконавець", 50000, 22)
    )
    print("\nПісля спроби додавання:")
    print(festival)

    festival.remove_musician("The Hardkiss")
    print("\nПісля видалення The Hardkiss:")
    print(festival)

    festival.add_musician(
        Musician("Запрошена зірка", 300000, 28)
    )
    print("\nФінальний стан фестивалю:")
    print(festival)


if __name__ == "__main__":
    main()