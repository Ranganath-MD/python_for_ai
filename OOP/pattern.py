# Encapsulation
class BankAccount:
    def __init__(self):
        self.__balance = 0  # private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount()
account.deposit(100)

print(account.get_balance())  # 100


# Inheritance

class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    pass


my_car = Car()
my_car.start()  # Vehicle started


# Polymorphism

class Bird:
    def make_sound(self):
        print("Chirp")


class Dog:
    def make_sound(self):
        print("Woof")


for animal in [Bird(), Dog()]:
    animal.make_sound()


# Abstraction
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


s = Square(4)
print(s.area())  # 16