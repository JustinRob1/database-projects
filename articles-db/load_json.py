import json
import os
import sys
import pymongo
from pymongo import MongoClient

def main():
    # We take the file path and the port number in as command line arguments
    file_path = "./" + sys.argv[1]
    port_number = sys.argv[2]
    client_path = "mongodb://localhost:{}".format(port_number)
    client  = MongoClient(client_path) # Get the client path
    db = client['291db']
    # Get names of the connections in the '291db' database
    collections = db.list_collection_names()
    if 'dblp' in collections: # If the collection 'dblp' already exists, we drop it
        db.drop_collection('dblp')
    if 'searchone' in collections:
        db.drop_collection('dblp')
    collection = db['dblp']
    # Run an os command using mongoimport to effectively obtain data from json file
    os.system("mongoimport --db 291db --collection dblp --file {} --batchSize 1000 --port {}".format(sys.argv[1], port_number))
    collection = db['dblp']
    collection.aggregate([{"$set": {'year': {'$toString': '$year'}}}, {"$out": "dblp"}])
    collection.create_index([("id", pymongo.TEXT), ("abstract", pymongo.TEXT), ("title", pymongo.TEXT), ("venue", pymongo.TEXT), ("authors", pymongo.TEXT), ("year", pymongo.TEXT)])
    client.close()

main()
