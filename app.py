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
    data = request.get_json() or request.form
    item_name = data.get('itemName')
    item_description = data.get('itemDescription')
    
    # Placeholder for MongoDB logic
    print(f"Received To-Do Item: {item_name} - {item_description}")
    
    return jsonify({"status": "success", "message": "Item received"}), 201

if __name__ == '__main__':
    app.run(debug=True)
