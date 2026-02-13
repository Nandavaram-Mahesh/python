from abc import ABC,abstractmethod

from enums import VehicleType

class Vehicle(ABC):
    def __init__(self,vehicle_no:str,vehicle_type:VehicleType):
        self.vehicle_no = vehicle_no
        self.vehicle_type = vehicle_type
        
class Car(Vehicle):
    def __init__(self,vehicle_no:str):
        super().__init__(vehicle_no,VehicleType.CAR)

class Bike(Vehicle):
    def __init__(self,vehicle_no:str):
        super().__init__(vehicle_no,VehicleType.BIKE)

class Truck(Vehicle):
    def __init__(self,vehicle_no:str):
        super().__init__(vehicle_no,VehicleType.TRUCK)

# meteor_350 = Bike('AP 39 QC 3421')

# print(meteor_350.vehicle_no)
        
