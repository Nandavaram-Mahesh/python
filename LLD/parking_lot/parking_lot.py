from floor import Floor
from vehicle import Vehicle
from ticket import Ticket
from payment import PaymentStrategy
from pricing import PricingStrategy

class ParkingLot:
    def __init__(self,pricing_strategy:PricingStrategy):
        self.floors = []
        self.pricing_strategy = pricing_strategy
        self.tickets = {}
        
    
    def add_floor(self,floor:Floor):
        self.floors.append(floor)
    
    def park_vehicle(self,vehicle:Vehicle)->Ticket:
        for floor in self.floors:
            # get the spot
            spot = floor.get_available_spot(vehicle.vehicle_type)
            if spot:
                # Assign the vehicle to the spot
                spot.assign_vehicle(vehicle)
                # Generate the ticket
                ticket = Ticket(str(len(self.tickets)+1),spot,vehicle,floor.floor_number)
                # add the ticket to the system
                self.tickets[ticket.ticket_id] = ticket 
                print(f'vehicle with licence_no {vehicle.vehicle_no} parked successfully in floor:{floor.floor_number} at spot_type:{spot.spot_type} and spotId:{spot.spot_id}')      
                return ticket    

    def unpark_vehicle(self,ticket_id: str, payment_strategy: PaymentStrategy):
        if ticket_id not in self.tickets:
            raise Exception("Invalid Ticket")
        # Get ticket based on ticket_id
        ticket = self.tickets[ticket_id]
        # Calculate amount using pricing_strategy
        amount = self.pricing_strategy.calculate(ticket)
        # Then pay the amount
        payment_strategy.pay(amount)
        # After successful payment free the spot
        ticket.spot.remove_vehicle()
        # Delete the ticket form the system
        del self.tickets[ticket_id]