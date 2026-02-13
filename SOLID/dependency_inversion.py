from abc import ABC, abstractmethod
# Anti Pattern - High level Module is dependent on Low Level Module
class Application:
    def __init__(self,sql_db,mongo_db):
        self.sql_db = sql_db
        self.mongo_db = mongo_db
    
    def saveToSql(self):
        self.sql_db.save()
    
    def saveToMongo(self):
        self.mongo_db.save()

# Dependency Inversion
class Persistance(ABC):
    @abstractmethod
    def save(self):
        pass

class MySql(Persistance):
    def save(self):
        print("Saving to MySQL")
        
class MongoDb(Persistance):
    def save(self):
        print("Saving to MongoDb")

class NewApplication:
    def __init__(self,persistance):
        self.persistance = persistance
    
    def save(self):
        self.persistance.save()

mysql=MySql()
amazon_application = NewApplication(mysql)
amazon_application.save()