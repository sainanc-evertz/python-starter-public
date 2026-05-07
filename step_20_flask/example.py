# Example: Flask Web Framework

from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

print("=== EXAMPLE 1: BASIC ROUTES ===\n")

@app.route('/')
def hello():
    print("✓ Hello route accessed")
    return 'Hello, World!'

@app.route('/about')
def about():
    print("✓ About route accessed")
    return 'This is the about page'

print("=== EXAMPLE 2: URL PARAMETERS ===\n")

@app.route('/user/<name>')
def greet_user(name):
    print(f"✓ Greet user: {name}")
    return f'Hello, {name}!'

@app.route('/post/<int:post_id>')
def get_post(post_id):
    print(f"✓ Get post: {post_id}")
    return f'Post ID: {post_id}'

print("=== EXAMPLE 3: GET AND POST ===\n")

@app.route('/data', methods=['GET'])
def get_data():
    print("✓ GET /data accessed")
    return jsonify({'message': 'This is GET request', 'method': 'GET'})

@app.route('/data', methods=['POST'])
def post_data():
    print("✓ POST /data accessed")
    return jsonify({'message': 'Data received', 'method': 'POST'}), 201

print("=== EXAMPLE 4: JSON REQUESTS ===\n")

@app.route('/submit', methods=['POST'])
def submit_data():
    data = request.get_json()
    print(f"✓ JSON data received: {data}")
    return jsonify({'received': data, 'status': 'success'})

print("=== EXAMPLE 5: QUERY PARAMETERS ===\n")

@app.route('/search')
def search():
    query = request.args.get('q', 'none')
    limit = request.args.get('limit', 10, type=int)
    print(f"✓ Search query: {query}, limit: {limit}")
    return jsonify({'query': query, 'limit': limit})

print("=== EXAMPLE 6: REST API ENDPOINTS ===\n")

@app.route('/api/users', methods=['GET'])
def get_users():
    users = [
        {'id': 1, 'name': 'Alice'},
        {'id': 2, 'name': 'Bob'}
    ]
    print("✓ GET all users")
    return jsonify(users)

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    print(f"✓ GET user {user_id}")
    return jsonify({'id': user_id, 'name': f'User {user_id}'})

print("=== EXAMPLE 7: ERROR HANDLING ===\n")

@app.errorhandler(404)
def not_found(error):
    print("✓ 404 error handled")
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    print("✓ 500 error handled")
    return jsonify({'error': 'Server error'}), 500

print("=== EXAMPLE 8: JSON RESPONSE ===\n")

@app.route('/api/status')
def status():
    response = {
        'status': 'running',
        'version': '1.0.0',
        'endpoints': 8
    }
    print("✓ Status endpoint accessed")
    return jsonify(response)

if __name__ == '__main__':
    print("\nFlask examples defined")
    print("Run with: flask run")
    print("Or: python app.py")
