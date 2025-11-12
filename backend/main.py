from dotenv import load_dotenv, find_dotenv
import os
import pprint
from pymongo import MongoClient
load_dotenv(find_dotenv())

password = os.getenv("MONGODB_PWD")

connection_string=f"mongodb+srv://admin:{password}@cluster0.xgdguao.mongodb.net/?appName=Cluster0"

client = MongoClient(connection_string)