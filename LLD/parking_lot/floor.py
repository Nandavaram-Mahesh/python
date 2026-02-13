from parking_spot import ParkingSpot
from enums import VehicleType

class Floor:
    def __init__(self,floor_number:str):
        self.floor_number = floor_number
        self.spots = []
    
    def add_spot(self,spot:ParkingSpot):
        self.spots.append(spot)
    
    def get_available_spot(self,vehicle_type:VehicleType):
        for spot in self.spots:
            if spot.vehicle_type == vehicle_type and spot.is_spot_available():
                return spot
        return None
    