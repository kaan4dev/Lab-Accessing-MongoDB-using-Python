from pymongo import MongoClient

user = 'root'
password = '4Qy9Dz7IpUoLRc8JQ7DlqWBC'
host='mongo'
connecturl = "mongodb://{}:{}@{}:27017/?authSource=admin".format(user,password,host)

print("Connecting to mongodb server")
connection = MongoClient(connecturl)

db = connection.training

collection = db.python

doc = {"lab":"Accessing mongodb using python", "Subject":"No SQL Databases"}

print("Inserting a document into collection...")
db.collection.insert_one(doc)

docs = db.collection.find()

print("Printing the documents in the collection...")

for document in docs:
    print(document)

connection.close()