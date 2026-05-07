# Step 21: SQLAlchemy ORM

## 🎯 What You'll Learn
- Object-relational mapping with SQLAlchemy
- Defining models and relationships
- Database sessions and transactions
- Querying data
- Migrations with Alembic
- Best practices for database operations

## 📚 Key Concepts

### What is SQLAlchemy?
SQLAlchemy is a powerful Python ORM and SQL toolkit:
- Abstraction over SQL databases
- Works with PostgreSQL, MySQL, SQLite, Oracle, etc.
- Object-relational mapping for Python classes
- Relationship management
- Query builder
- Session management

### Basic Setup
```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
```

### Defining Models
```python
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    email = Column(String, unique=True)
    age = Column(Integer)

Base.metadata.create_all(bind=engine)
```

### Relationships
```python
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey

class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True)
    title = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="posts")

User.posts = relationship("Post", back_populates="user")
```

### CRUD Operations
```python
session = SessionLocal()

# Create
user = User(name="Alice", email="alice@example.com", age=30)
session.add(user)
session.commit()

# Read
user = session.query(User).filter(User.email == "alice@example.com").first()

# Update
user.age = 31
session.commit()

# Delete
session.delete(user)
session.commit()
```

### Querying
```python
# Filter
users = session.query(User).filter(User.age > 25).all()

# Order by
users = session.query(User).order_by(User.name).all()

# Limit and offset
users = session.query(User).limit(10).offset(0).all()

# Joins
posts = session.query(Post).join(User).filter(User.name == "Alice").all()
```

## Installation
```bash
pip install sqlalchemy
```

## 🔑 Key Takeaways
1. ✅ SQLAlchemy abstracts database complexity
2. ✅ Define databases as Python classes
3. ✅ Relationships simplify data navigation
4. ✅ Session management for transactions
5. ✅ Powerful query API
6. ✅ Works with multiple database engines

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
