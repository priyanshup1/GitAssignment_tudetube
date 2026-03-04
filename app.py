from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Route for Part 2
@app.route('/api')
def get_data():
    with open('data.json', 'r') as f:
        import json
        data = json.load(f)
    return jsonify(data)

# Route for Part 3
@app.route('/todo')
def todo_page():
    return render_template('todo.html')

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    # In master_2, this will store to MongoDB
    data = request.json if request.is_json else request.form
    item_name = data.get('itemName')
    item_description = data.get('itemDescription')
    
    # MongoDB storage logic
    try:
        from pymongo import MongoClient
        client = MongoClient('mongodb://localhost:27017/')
        db = client['todo_db']
        collection = db['items']
        
        todo_item = {
            "itemName": item_name,
            "itemDescription": item_description
        }
        collection.insert_one(todo_item)
        message = "Item stored in MongoDB successfully"
    except Exception as e:
        print(f"MongoDB Error: {e}")
        message = f"Item received but MongoDB failed: {e}"
    
    return jsonify({"status": "success", "message": message}), 201

if __name__ == '__main__':
    app.run(debug=True)
