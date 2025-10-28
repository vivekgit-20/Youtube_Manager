from pymongo import MongoClient

# Connection URI (replace atlasidpw with your actual DB password)
uri = "mongodb+srv://vivek20_9:atlasidpw@vivek20-9.smrxmf5.mongodb.net/?retryWrites=true&w=majority&appName=vivek20-9"

client = MongoClient(uri)

# Try accessing the test database
db = client["test_database"]

# Test connection
try:
    print("Databases:", client.list_database_names())
except Exception as e:
    print("Error:", e)
