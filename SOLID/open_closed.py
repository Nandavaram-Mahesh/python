from abc import ABC,abstractmethod
# Open for extension and closed for modification

# Anti Pattern
class DBStorage:
    def save_to_sql(self,sql_connection):
        print(self.sql_connecction)
    def save_to_mongo(self,mongoose_uri):
        print(self.mongoose_uri)
    

# OCP
class DBStorage(ABC):
    @abstractmethod
    def save(self):
        pass

class Mongodb(DBStorage):
    def save(self):
        print('saving to mongodb')

class MySQL(DBStorage):
    def save(self):
        print('saving to MySQL')

class Postgres(DBStorage):
    def save(self):
        print('saving to Postgres')



