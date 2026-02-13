from abc import ABC,abstractmethod
class Car(ABC):
    @abstractmethod
    def accelerate(self):
        pass


class ElectricCar(Car):
    def accelerate(self):
        print('Electric Car Accelerating')

class ManualCar(Car):
    def accelerate(self):
        return print('Manual Car Accelerating')


    