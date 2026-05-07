# Step 22: WebSocket Real-Time Communication

## 🎯 What You'll Learn
- WebSocket protocol and real-time communication
- Using Flask-SocketIO for WebSocket support
- Client-server two-way communication
- Event handling and namespaces
- Broadcasting and rooms
- Building real-time applications

## 📚 Key Concepts

### What is WebSocket?
WebSocket is a protocol for real-time bidirectional communication:
- Persistent connection between client and server
- Lower latency than polling
- Bidirectional communication
- Perfect for live chat, notifications, gaming
- Compared to HTTP: long-lived connection, not request-response
- Binary and text data support

### Flask-SocketIO Setup
```python
from flask import Flask
from flask_socketio import SocketIO, emit, join_room, leave_room

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
socketio = SocketIO(app)

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('response', {'data': 'Connected'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')
```

### Emit Events
```python
# Server sends to client
emit('message', {'data': 'Hello client'})

# Client sends to server
@socketio.on('client_message')
def handle_message(data):
    print(f'Received: {data}')
    emit('response', {'data': f'Got: {data}'})
```

### Broadcasting
```python
# Send to all connected clients
emit('broadcast', {'data': 'Message for all'}, broadcast=True)

# Send to all except sender
emit('broadcast', {'data': 'Message'}, skip_sid=request.sid)
```

### Rooms
```python
from flask_socketio import rooms

@socketio.on('join')
def on_join(data):
    join_room(data['room'])
    emit('message', {'data': f'User joined {data["room"]}'}, room=data['room'])

@socketio.on('leave')
def on_leave(data):
    leave_room(data['room'])
    emit('message', {'data': f'User left'}, room=data['room'])
```

### Namespaces
```python
@socketio.on('connect', namespace='/chat')
def chat_connect():
    emit('response', {'data': 'Connected to chat'})

@socketio.on('message', namespace='/chat')
def chat_message(data):
    emit('response', {'data': f'Chat: {data}'})
```

### Client Side (JavaScript)
```javascript
const socket = io();

socket.on('connect', function() {
    console.log('Connected');
});

socket.emit('message', 'Hello server');

socket.on('response', function(data) {
    console.log(data);
});
```

## Installation
```bash
pip install flask-socketio python-socketio
```

## 🔑 Key Takeaways
1. ✅ WebSocket for real-time bidirectional communication
2. ✅ Flask-SocketIO simplifies WebSocket usage
3. ✅ Event-driven architecture
4. ✅ Broadcasting to multiple clients
5. ✅ Rooms for group communication
6. ✅ Perfect for live updates, chat, notifications

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
