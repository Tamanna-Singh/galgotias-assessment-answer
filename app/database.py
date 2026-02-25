import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get MongoDB Atlas URL from environment
MONGO_URL = os.getenv("MONGO_URL")

# Create Mongo Client
client = MongoClient(MONGO_URL)

# Create Database
database = client["atlas_user_product_db"]

# Define Collections
users_collection = database["users"]
products_collection = database["products"]
