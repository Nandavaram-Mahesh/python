# Anti Pattern
class OrderService:
    def process_order(self):
        pass
    def validate_order(self):
        pass
    def save_to_db(self):
        pass
    def notify_customer(self):
        pass

# Single Responsibility

class Repository:
    def save_to_db(self):
        pass
class NotificationService:
    def notify_customer(self):
        pass
class OrderValidation:
    def validate_order(self):
        pass
    
class OrderService:
    def __init__(self,repository,notification_service,order_validation):
        self.repository = repository
        self.notification = notification_service
        self.order_validation = order_validation

    def process_order(self):
        self.repository.save_to_db()
        self.notification.notify_customer()
        self.order_validation.validate_order()
    
        