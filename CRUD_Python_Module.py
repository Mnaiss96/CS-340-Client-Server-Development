
from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """CRUD operations for the AAC animal collection."""

    def __init__(self, username, password):
        """Initialize the MongoDB connection."""
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin"
        )

        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert a document and return True if successful."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.inserted_id is not None
        except PyMongoError as error:
            print("Create error:", error)
            return False

    def read(self, query):
        """Return matching documents as a list."""
        if not isinstance(query, dict):
            return []

        try:
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print("Read error:", error)
            return []

    def update(self, query, data):
        """Update matching documents and return modified count."""
        # Prevent accidental updates to the entire collection.
        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(data, dict) or not data:
            return 0

        try:
            result = self.collection.update_many(query, data)
            return result.modified_count
        except PyMongoError as error:
            print("Update error:", error)
            return 0

    def delete(self, query):
        """Delete matching documents and return deleted count."""
        # Prevent accidental deletion of the entire collection.
        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print("Delete error:", error)
            return 0

    def close(self):
        """Close the MongoDB connection."""
        self.client.close()
