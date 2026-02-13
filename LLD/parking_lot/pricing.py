from datetime import datetime
from abc import ABC,abstractmethod

from ticket import Ticket


class PricingStrategy(ABC):

    @abstractmethod
    def calculate(self, ticket: Ticket) -> float:
        pass
    
class HourlyPricingStrategy(PricingStrategy):

    def __init__(self, rate_per_hour: float):
        self.rate_per_hour = rate_per_hour

    def calculate(self, ticket: Ticket) -> float:
        duration = datetime.now() - ticket.entry_time
        hours = max(1, duration.total_seconds() // 3600)
        return hours * self.rate_per_hour
    