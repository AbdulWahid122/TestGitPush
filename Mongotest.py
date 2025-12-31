import pymongo
from urllib.parse import quote_plus

# Encode username and password
username = quote_plus("abdulwahidshaikh688")
password = quote_plus("Wahid@619")  # @ will become %40

# Create MongoDB URI
uri = f"mongodb+srv://{username}:{password}@cluster0.c08uesf.mongodb.net/?appName=Cluster0"

# Connect
client = pymongo.MongoClient(uri)

# Access a database (test database here)
db = client.test

print(db)

d={
    "name":"wahid",
    'email':'wahid@ineuron.ai',
    'surname':'shaikh'
}

'just a changes to see if github'

db1=client['mangotest']

coll=db1['test']

coll.insert_one(d)