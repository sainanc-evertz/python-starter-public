# Step 20: Flask Web Framework

## 🎯 What You'll Learn
- Building web applications with Flask
- Routes and URL handling
- Request/response handling
- Templates with Jinja2
- JSON APIs
- Error handling in web apps

## 📚 Key Concepts

### What is Flask?
Flask is a lightweight Python web framework:
- Simple and flexible
- Minimal dependencies
- Perfect for REST APIs and web apps
- Template support with Jinja2
- Built-in development server
- Easy to extend with extensions

### Basic Application
```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, World!'

if __name__ == '__main__':
    app.run(debug=True)
```

### Routes and Methods
```python
@app.route('/users', methods=['GET'])
def get_users():
    return {'users': []}

@app.route('/users', methods=['POST'])
def create_user():
    return {'created': True}, 201

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    return {'id': user_id, 'name': 'Alice'}

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    return {'id': user_id, 'updated': True}
```

### Request Handling
```python
from flask import request

@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    name = request.args.get('name')
    return {'data': data}
```

### Templates
```python
from flask import render_template

@app.route('/profile/<name>')
def profile(name):
    return render_template('profile.html', name=name)
```

### JSON Responses
```python
from flask import jsonify

@app.route('/api/data')
def get_data():
    return jsonify({'status': 'success', 'data': [1, 2, 3]})
```

### Error Handling
```python
@app.errorhandler(404)
def not_found(error):
    return {'error': 'Not found'}, 404

@app.errorhandler(500)
def server_error(error):
    return {'error': 'Server error'}, 500
```

## Installation
```bash
pip install flask
```

## Running
```bash
# Development
python app.py

# With debug mode
FLASK_ENV=development flask run

# Custom port
flask run --port 5001
```

## 🔑 Key Takeaways
1. ✅ Flask is lightweight and flexible
2. ✅ Decorators define routes easily
3. ✅ Supports both HTML and JSON responses
4. ✅ Built-in development server
5. ✅ Easy error handling
6. ✅ Extensible with plugins

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
