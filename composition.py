# Composition means one class contains an object of another class. It models a “has-a” relationship—for example, a Car has an Engine.

class Engine:
  def start(self):
    return "Engine Started"

class Car:
  def __init__(self, name):
    self.name = name
    self.engine = Engine()

  def start_car(self):
    print(f"{self.name}: {self.engine.start()}")

my_car = Car("Swift")
my_car.start_car()