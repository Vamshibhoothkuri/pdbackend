# from fastapi import FastAPI
# from motor.motor_asyncio import AsyncIOMotorClient

# app = FastAPI()

# MONGO_URL = "mongodb://admin:admin123@ac-kelbqj8-shard-00-00.d2m34of.mongodb.net:27017,ac-kelbqj8-shard-00-01.d2m34of.mongodb.net:27017,ac-kelbqj8-shard-00-02.d2m34of.mongodb.net:27017/?ssl=true&replicaSet=atlas-in0630-shard-0&authSource=admin&appName=pdcluster"

# client = AsyncIOMotorClient(MONGO_URL)

# db = client["interior_db"]
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URL = os.getenv("mongodb://admin:admin123@ac-kelbqj8-shard-00-00.d2m34of.mongodb.net:27017,ac-kelbqj8-shard-00-01.d2m34of.mongodb.net:27017,ac-kelbqj8-shard-00-02.d2m34of.mongodb.net:27017/?ssl=true&replicaSet=atlas-in0630-shard-0&authSource=admin&appName=pdcluster")

client = AsyncIOMotorClient(MONGO_URL)

db = client["interior_db"]