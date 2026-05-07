# Example: SQLAlchemy ORM

from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

# Setup
engine = create_engine('sqlite:///:memory:')
Session = sessionmaker(bind=engine)
Base = declarative_base()

print("=== EXAMPLE 1: DEFINE MODELS ===\n")

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True)
    age = Column(Integer)

class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True)
    title = Column(String)
    content = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)
print("✓ Models created")

print("\n=== EXAMPLE 2: CREATE RECORDS ===\n")

session = Session()

user1 = User(username="alice", email="alice@example.com", age=30)
user2 = User(username="bob", email="bob@example.com", age=25)

session.add_all([user1, user2])
session.commit()
print("✓ Users created")

print("\n=== EXAMPLE 3: READ RECORDS ===\n")

users = session.query(User).all()
print(f"✓ Retrieved {len(users)} users")

user = session.query(User).filter(User.username == "alice").first()
print(f"✓ Found user: {user.username} ({user.email})")

print("\n=== EXAMPLE 4: UPDATE RECORDS ===\n")

user = session.query(User).filter(User.username == "alice").first()
user.age = 31
session.commit()
print("✓ Updated user age to 31")

print("\n=== EXAMPLE 5: DELETE RECORDS ===\n")

user = session.query(User).filter(User.username == "bob").first()
session.delete(user)
session.commit()
print("✓ Deleted user bob")

print("\n=== EXAMPLE 6: RELATIONSHIPS ===\n")

# Create posts
post1 = Post(title="Post 1", content="Content 1", user_id=user1.id)
post2 = Post(title="Post 2", content="Content 2", user_id=user1.id)

session.add_all([post1, post2])
session.commit()
print("✓ Posts created")

print("\n=== EXAMPLE 7: QUERY WITH JOINS ===\n")

posts = session.query(Post).filter(Post.user_id == user1.id).all()
print(f"✓ Found {len(posts)} posts for user")

print("\n=== EXAMPLE 8: FILTERING AND ORDERING ===\n")

users = session.query(User).order_by(User.age).all()
print(f"✓ Users ordered by age: {[u.username for u in users]}")

print("\n=== All examples completed ===")
