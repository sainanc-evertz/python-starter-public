# Solutions: Step 20 - Flask Web Framework

from flask import Flask, request, jsonify

app = Flask(__name__)

print("=" * 50)
print("SOLUTION 1: Basic Todo API")
print("=" * 50)

todos = []

@app.route('/todos', methods=['GET'])
def get_todos():
    print("✓ GET /todos")
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def create_todo():
    data = request.get_json()
    todo = {
        'id': len(todos) + 1,
        'title': data.get('title'),
        'completed': False
    }
    todos.append(todo)
    print("✓ POST /todos - created")
    return jsonify(todo), 201

print("\n" + "=" * 50)
print("SOLUTION 2: URL Parameters")
print("=" * 50)

products = {
    1: {'id': 1, 'name': 'Laptop', 'price': 999.99},
    2: {'id': 2, 'name': 'Phone', 'price': 599.99},
    3: {'id': 3, 'name': 'Tablet', 'price': 399.99}
}

@app.route('/product/<int:product_id>')
def get_product(product_id):
    product = products.get(product_id)
    if product:
        print(f"✓ GET /product/{product_id}")
        return jsonify(product)
    return jsonify({'error': 'Product not found'}), 404

print("\n" + "=" * 50)
print("SOLUTION 3: Query Strings")
print("=" * 50)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    category = request.args.get('category', 'all')
    limit = request.args.get('limit', 10, type=int)
    
    results = {
        'query': query,
        'category': category,
        'limit': limit,
        'results': []
    }
    print(f"✓ Search: q={query}, category={category}, limit={limit}")
    return jsonify(results)

print("\n" + "=" * 50)
print("SOLUTION 4: Request Data")
print("=" * 50)

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    errors = []
    if not data.get('name'):
        errors.append('Name required')
    if not data.get('email'):
        errors.append('Email required')
    if not data.get('age'):
        errors.append('Age required')
    
    if errors:
        return jsonify({'errors': errors}), 400
    
    result = {
        'status': 'success',
        'message': 'User registered',
        'data': data
    }
    print("✓ User registered")
    return jsonify(result), 201

print("\n" + "=" * 50)
print("SOLUTION 5: Multiple HTTP Methods")
print("=" * 50)

items = {'1': 'Item 1', '2': 'Item 2'}

@app.route('/items/<item_id>', methods=['GET', 'PUT', 'DELETE'])
def manage_item(item_id):
    if request.method == 'GET':
        if item_id in items:
            print(f"✓ GET /items/{item_id}")
            return jsonify({'id': item_id, 'name': items[item_id]})
        return jsonify({'error': 'Not found'}), 404
    
    elif request.method == 'PUT':
        data = request.get_json()
        items[item_id] = data.get('name', f'Item {item_id}')
        print(f"✓ PUT /items/{item_id}")
        return jsonify({'id': item_id, 'name': items[item_id]})
    
    elif request.method == 'DELETE':
        if item_id in items:
            del items[item_id]
            print(f"✓ DELETE /items/{item_id}")
            return '', 204
        return jsonify({'error': 'Not found'}), 404

print("\n" + "=" * 50)
print("SOLUTION 6: Error Handling")
print("=" * 50)

@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request'}), 400

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

print("✓ Error handlers defined")

print("\n" + "=" * 50)
print("SOLUTION 7: Headers and Status Codes")
print("=" * 50)

@app.route('/api/resource', methods=['POST'])
def create_resource():
    data = request.get_json()
    resource = {'id': 1, 'data': data}
    response = jsonify(resource)
    response.headers['X-Custom-Header'] = 'Custom Value'
    print("✓ Resource created with custom headers")
    return response, 201

print("\n" + "=" * 50)
print("SOLUTION 8: API Response Format")
print("=" * 50)

def make_response(status, data=None, error=None):
    return jsonify({
        'status': status,
        'data': data,
        'error': error
    })

@app.route('/api/data')
def get_api_data():
    print("✓ Consistent API response")
    return make_response('success', {'items': [1, 2, 3]})

print("\n" + "=" * 50)
print("All solutions defined")
print("=" * 50)
