from pricing import HourlyPricingStrategy
from parking_lot import ParkingLot
from floor import Floor
from parking_spot import ParkingSpot
from enums import VehicleType,SpotType
from payment import CashPayment
from vehicle import Car
 
if __name__ == "__main__":
    pricing = HourlyPricingStrategy(rate_per_hour=20)
    parking_lot = ParkingLot(pricing)

    floor1 = Floor(1)
    floor1.add_spot(ParkingSpot("1A",SpotType.MEDIUM.value, VehicleType.CAR))
    floor1.add_spot(ParkingSpot("1B",SpotType.COMPACT.value,VehicleType.BIKE))

    parking_lot.add_floor(floor1)

    car = Car("KA-01-1234")
    ticket = parking_lot.park_vehicle(car)

    # Later...
    # parking_lot.unpark_vehicle(ticket.ticket_id, CashPayment())