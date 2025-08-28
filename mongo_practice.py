from pymongo import MongoClient

user = 'root'
password = '4Qy9Dz7IpUoLRc8JQ7DlqWBC'
host = 'mongo'
connecturl = "mongodb://{}:{}@{}:27017/?authSource=admin".format(user,password,host)

print("Connecting to mongodb server")
connection = MongoClient(connecturl)

db = connection.training  

collection = db.mongodb_glossary

docs = [
    {"database": "a database contains collections"},
    {"collection": "a collection stores the documents"},
    {"document": "a document contains the data in the form of key value pairs."}
]

collection.insert_many(docs)

for doc in collection.find():
    print(doc)

client.close()
