class Person:
    def __init__(self, name, age, occupation):
        self.name = name
        self.age = age
        self.occupation = occupation

    def __str__(self):
        return f"{self.name}, {self.age} yosh, {self.occupation}"

    def __repr__(self):
        return f"Person('{self.name}', {self.age}, '{self.occupation}')"

# Test
person = Person("John Doe", 30, "Inzhener")
print(person)  # John Doe, 30 yosh, Inzhener
print(repr(person))  # Person('John Doe', 30, 'Inzhener')
```

Klass `Person` yaratildi. Uning `__init__` metodida `name`, `age` va `occupation` atributlari yaratildi. `__str__` metodida klassni string sifatida qaytarish uchun string formatlangan metod yozildi. `__repr__` metodida klassni string sifatida qaytarish uchun string formatlangan metod yozildi. `Person` klassi yaratildi va uning `__str__` va `__repr__` metodlari test qilindi.
