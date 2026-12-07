import pymongo

server = "mongodb://localhost:27017/"
client = pymongo.MongoClient(server)
db = client["Bank"]
col = db["comptes"]