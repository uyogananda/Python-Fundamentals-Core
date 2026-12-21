class Database:
    def query(self,sql):
        print("Exucuting :",sql)
class DatabaseConnection:
    def __enter__(self):
        print("Started :")
        return Database()
    def __exit__(self, exc_type, exc, tb):
        print("Completed Query")

with DatabaseConnection() as db:
    db.query("This is Sql connection ...")