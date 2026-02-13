from enum import Enum

class VehicleType(Enum):
    BIKE = 1
    CAR = 2
    TRUCK = 3 

class SpotType(Enum):
    COMPACT='small'
    MEDIUM='medium'
    LARGE='large'

class PaymentType(Enum):
    UPI = "upi"
    CREDIT_CARD='credit_card'
    DEBIT_CARD='debit_card'
