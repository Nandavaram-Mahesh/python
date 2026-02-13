from abc import ABC,abstractmethod

class PaymentStrategy(ABC):

    @abstractmethod
    def pay(self, amount: float):
        pass

class CashPayment(PaymentStrategy):

    def pay(self, amount: float):
        print(f"Paid {amount} using Cash")

class CardPayment(PaymentStrategy):
    
    def pay(self,amount:float):
        print(f'Paid {amount} using card')
 
 