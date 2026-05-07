# Solutions: Step 22 - WebSocket Real-Time Communication

from flask import Flask
from flask_socketio import SocketIO, emit, join_room, leave_room
import uuid
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
socketio = SocketIO(app, cors_allowed_origins="*")

print("=" * 50)
print("SOLUTION 1: Basic Connection Handler")
print("=" * 50)

@socketio.on('connect')
def handle_connect():
    print("✓ Client connected")
    emit('response', {'data': 'Welcome!'})

@socketio.on('disconnect')
def handle_disconnect():
    print("✓ Client disconnected")

print("\n" + "=" * 50)
print("SOLUTION 2: Echo Server")
print("=" * 50)

@socketio.on('message')
def handle_message(data):
    print(f"✓ Message received: {data}")
    emit('echo', {'data': f'Echo: {data}'})

@socketio.on('custom_message')
def handle_custom(data):
    print(f"✓ Custom message: {data}")
    emit('custom_response', {
        'type': data.get('type'),
        'data': data.get('content')
    })

print("\n" + "=" * 50)
print("SOLUTION 3: Broadcasting")
print("=" * 50)

@socketio.on('broadcast')
def handle_broadcast(data):
    print(f"✓ Broadcasting: {data}")
    emit('broadcast_message', 
         {'message': data}, 
         broadcast=True)

print("\n" + "=" * 50)
print("SOLUTION 4: Chat Rooms")
print("=" * 50)

@socketio.on('join')
def on_join(data):
    room = data['room']
    join_room(room)
    print(f"✓ Joined room: {room}")
    emit('room_update', 
         {'message': f'User joined {room}'}, 
         room=room)

@socketio.on('leave')
def on_leave(data):
    room = data['room']
    leave_room(room)
    print(f"✓ Left room: {room}")
    emit('room_update', 
         {'message': f'User left {room}'}, 
         room=room)

@socketio.on('room_message')
def handle_room_message(data):
    room = data['room']
    message = data['message']
    print(f"✓ Room message in {room}: {message}")
    emit('message', 
         {'data': message}, 
         room=room)

print("\n" + "=" * 50)
print("SOLUTION 5: User Count")
print("=" * 50)

user_count = 0

@socketio.on('connect')
def on_connect():
    global user_count
    user_count += 1
    print(f"✓ Users online: {user_count}")
    emit('user_count', {'count': user_count}, broadcast=True)

@socketio.on('disconnect')
def on_disconnect():
    global user_count
    user_count = max(0, user_count - 1)
    print(f"✓ Users online: {user_count}")
    emit('user_count', {'count': user_count}, broadcast=True)

print("\n" + "=" * 50)
print("SOLUTION 6: Notifications")
print("=" * 50)

notifications = {}

@socketio.on('notify_all')
def notify_all(data):
    notification = {
        'id': str(uuid.uuid4()),
        'message': data['message'],
        'timestamp': datetime.now().isoformat()
    }
    print(f"✓ Notification sent to all")
    emit('notification', notification, broadcast=True)

@socketio.on('notify_user')
def notify_user(data):
    notification = {
        'message': data['message'],
        'timestamp': datetime.now().isoformat()
    }
    print(f"✓ Notification for specific user")
    emit('notification', notification)

print("\n" + "=" * 50)
print("SOLUTION 7: Real-time Data Updates")
print("=" * 50)

@socketio.on('subscribe')
def subscribe(data):
    feed = data['feed']
    join_room(f'feed_{feed}')
    print(f"✓ Subscribed to {feed}")
    emit('subscribed', {'feed': feed})

@socketio.on('publish_update')
def publish_update(data):
    feed = data['feed']
    update = data['data']
    print(f"✓ Publishing to {feed}: {update}")
    emit('data_update', 
         {'feed': feed, 'data': update}, 
         room=f'feed_{feed}')

print("\n" + "=" * 50)
print("SOLUTION 8: Acknowledgements")
print("=" * 50)

@socketio.on('confirm')
def handle_confirm(data, callback=None):
    print(f"✓ Confirmation requested")
    if callback:
        callback({
            'status': 'confirmed',
            'message': f'Received: {data}',
            'timestamp': datetime.now().isoformat()
        })

@socketio.on('ping')
def handle_ping(callback=None):
    print(f"✓ Ping received")
    if callback:
        callback({'status': 'pong'})

print("\n" + "=" * 50)
print("All solutions defined")
print("=" * 50)
