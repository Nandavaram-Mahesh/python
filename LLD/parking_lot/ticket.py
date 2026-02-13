from datetime import datetime

class Ticket:
    def __init__(self,ticket_id,spot,vehicle,floor_id):
        self.ticket_id = ticket_id
        self.spot = spot   
        self.vehicle = vehicle
        self.floor_id = floor_id
        self.entry_time = datetime.now()

        