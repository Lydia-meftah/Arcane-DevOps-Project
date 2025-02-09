from flask import Flask, request, jsonify
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client['arcane_db']
collection = db['hextech_items']

@app.route('/')
def home():
    return "Welcome to Arcane's Hextech Inventory!"

# Create an item
@app.route('/items', methods=['POST'])
def create_item():
    data = request.json
    if not data or 'name' not in data:
        return jsonify({'error': 'Invalid data'}), 400
    
    collection.insert_one(data)
    return jsonify({'message': 'Item created', 'data': data}), 201

# Read all items
@app.route('/items', methods=['GET'])
def get_items():
    items = list(collection.find({}, {'_id': 0}))
    return jsonify(items), 200

# Update an item
@app.route('/items/<string:name>', methods=['PUT'])
def update_item(name):
    data = request.json
    result = collection.update_one({'name': name}, {'$set': data})
    
    if result.matched_count == 0:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify({'message': 'Item updated', 'data': data}), 200

# Delete an item
@app.route('/items/<string:name>', methods=['DELETE'])
def delete_item(name):
    result = collection.delete_one({'name': name})
    if result.deleted_count == 0:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify({'message': 'Item deleted'}), 200

# Health check endpoint
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(debug=True)
