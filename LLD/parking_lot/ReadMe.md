🟢 Functional Requirements (Ask Smart Questions)

# Extinsible
    1. Should the parkinglot have multiple floors?
    2. Do we support multiple Vehicle Types?(Car,Bike,Trucks)
    3. Do we support different parking spot types?
    4. Does system support different payment methods? (Upi,DebitCard , CreditCard)
    5. Does system support different pricing strategies?(Hourly,PeakHours,festivals)
    6. Do we have display boards for each floor?
    7. Do we have exit panels for each floor or one exit panel where payment happens?

## Assume interviewer answers:
    1. Yes, multiple floors
    2. Vehicle types: Car, Bike, Truck
    3. Spot types match vehicle types
    4. Automatic spot assignment
    5. hourly pricing
    6. Payment at exit
    7. Ticket generated at entry
    8. No pre-booking


🧱 Step 2: Identify Core Entities (Nouns → Classes)
    
    1.ParkingLot
    2.Floors ---> Done
    3.ParkingSpot --> Done
    4.Vehicle ---> Done
    5.EntryGate
    6.ExitGate
    7.Ticket ---> Done
    8.Vehicle Type --> Done
    9.Parkingspot Type ---> Done
    10. Payment Type ---> Done
    11. Payment Strategy
    12. Pricing Strategy

🧠 Step 3: Identify Responsibilities

#   ParkingLot → manages floors
#   Floor → manages spots
#   ParkingSpot → holds vehicle
#   Ticket → contains entry time , spot id , floor id
#   Payment → calculates amount


🏗 Step 4: Design Class Structure

