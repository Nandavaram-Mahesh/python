from abc import ABC,abstractmethod

class Vehicle(ABC):
    
    def start(self):
        pass
    def accelrate(self):
        pass
    def stop(self):
        pass
    

class Car(Vehicle):
    def __init__(self,brand):
        self.brand=brand
    
    def start(self):
        print(f'starting {self.brand} car')
    
    def accelrate(self):
        print(f'Accelerating {self.brand} from 0-100')
        
    def stop(self):
        print(f'Pressing Brakes shh....... {self.brand} stopped')
        

ferrari_bernando = Car('ferrari')

ferrari_bernando.start()

