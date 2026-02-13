from enums import SpotType,VehicleType

from vehicle import Vehicle

class ParkingSpot:
    
    def __init__(self,spot_id:str,spot_type:SpotType,vehicle_type:VehicleType):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.vehicle_type = vehicle_type
        self.vehicle = None
    
    def is_spot_available(self):
        return self.vehicle is None
    
    def assign_vehicle(self,vehicle:Vehicle):
        if not self.is_spot_available():
           raise Exception("Spot already occupied") 
        self.vehicle = vehicle
        
    def remove_vehicle(self):
        self.vehicle = None
    
        