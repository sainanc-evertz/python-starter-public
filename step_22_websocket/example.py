# Example: WebSocket Real-Time Communication

from flask import Flask, render_template_string
from flask_socketio import SocketIO, emit, join_room, leave_room, rooms

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
socketio = SocketIO(app, cors_allowed_origins="*")

print("=== EXAMPLE 1: BASIC CONNECTION ===\n")

@socketio.on('connect')
def handle_connect():
    print(f"✓ Client connected")
    emit('response', {'data': 'Welcome to WebSocket!'})

@socketio.on('disconnect')
def handle_disconnect():
    print(f"✓ Client disconnected")

print("=== EXAMPLE 2: MESSAGE EVENTS ===\n")

@socketio.on('message')
def handle_message(data):
    print(f"✓ Received message: {data}")
    emit('response', {'data': f'Echo: {data}'})

print("=== EXAMPLE 3: CUSTOM EVENTS ===\n")

@socketio.on('custom_event')
def handle_custom(data):
    print(f"✓ Custom event: {data}")
    emit('custom_response', {'status': 'success', 'data': data})

print("=== EXAMPLE 4: BROADCASTING ===\n")

@socketio.on('broadcast_message')
def handle_broadcast(data):
    print(f"✓ Broadcasting: {data}")
    emit('broadcast_response', 
         {'data': f'Broadcast: {data}'}, 
         broadcast=True)

print("=== EXAMPLE 5: ROOMS ===\n")

@socketio.on('join_room')
def on_join(data):
    room = data['room']
    join_room(room)
    print(f"✓ User joined room: {room}")
    emit('status', 
         {'msg': f'User joined {room}'}, 
         room=room)

@socketio.on('leave_room')
def on_leave(data):
    room = data['room']
    leave_room(room)
    print(f"✓ User left room: {room}")
    emit('status', 
         {'msg': f'User left {room}'}, 
         room=room)

print("=== EXAMPLE 6: ROOM MESSAGING ===\n")

@socketio.on('room_message')
def handle_room_message(data):
    room = data['room']
    message = data['message']
    print(f"✓ Message in room {room}: {message}")
    emit('room_response', 
         {'data': f'Room message: {message}'}, 
         room=room)

print("=== EXAMPLE 7: NAMESPACES ===\n")

@socketio.on('connect', namespace='/chat')
def chat_connect():
    print(f"✓ Client connected to /chat namespace")
    emit('response', {'data': 'Connected to chat'})

@socketio.on('message', namespace='/chat')
def chat_message(data):
    print(f"✓ Chat message: {data}")
    emit('response', 
         {'data': f'Chat: {data}'}, 
         namespace='/chat')

print("=== EXAMPLE 8: ACKNOWLEDGEMENTS ===\n")

@socketio.on('ping')
def handle_ping(data, callback=None):
    print(f"✓ Ping received: {data}")
    if callback:
        callback({'status': 'pong', 'echo': data})

print("\n=== WebSocket examples defined ===")
print("To run: socketio.run(app, debug=True)")
