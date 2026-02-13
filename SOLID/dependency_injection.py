# Service class has a Dependency
class Database:
    def connect(self):
        print('Connecting to DB') 
        
# Here the service is dependent on Database
class Service:
    def __init__(self):
        self.db = Database() # Tightly Coupled
    def get_data(self):
        return self.db.connect()


# Dependency Injection -- Here the DIService is not dependent on Database
class DIService:
    def __init__(self,db):
        self.db = db
    
    def get_data(self):
        self.db.connect()
        
