from pymongo import MongoClient

user = 'root'
password = '4Qy9Dz7IpUoLRc8JQ7DlqWBC'
host = 'mongo'
connecturl = "mongodb://{}:{}@{}:27017/?authSource=admin".format(user,password,host)

print("Connecting...")
connection = MongoClient(connecturl)

print("Getting databases...")
dbs = connection.list_database_names()

for db in dbs:
    print(db)

print("Closing connection...")
connection.close()