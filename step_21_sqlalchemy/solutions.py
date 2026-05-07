# Solutions: Step 21 - SQLAlchemy ORM

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Table, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

engine = create_engine('sqlite:///:memory:')
Session = sessionmaker(bind=engine)
Base = declarative_base()

print("=" * 50)
print("SOLUTION 1: Student and Course Models")
print("=" * 50)

# Association table for many-to-many
student_course = Table(
    'student_course',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id')),
    Column('course_id', Integer, ForeignKey('courses.id'))
)

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, index=True)
    email = Column(String, unique=True)
    enrollment_date = Column(DateTime, default=datetime.utcnow)
    courses = relationship("Course", secondary=student_course)

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True)
    title = Column(String)
    instructor = Column(String)
    credits = Column(Integer)

Base.metadata.create_all(engine)
print("✓ Models created with many-to-many relationship")

print("\n" + "=" * 50)
print("SOLUTION 2: CRUD Operations")
print("=" * 50)

session = Session()

# Create
student1 = Student(name="Alice", email="alice@uni.edu")
student2 = Student(name="Bob", email="bob@uni.edu")
session.add_all([student1, student2])
session.commit()
print("✓ Created students")

# Read
students = session.query(Student).all()
print(f"✓ Retrieved {len(students)} students")

student = session.query(Student).filter(Student.name == "Alice").first()
print(f"✓ Found: {student.name} - {student.email}")

# Update
student.email = "alice.new@uni.edu"
session.commit()
print("✓ Updated email")

# Delete
session.delete(student2)
session.commit()
print("✓ Deleted student Bob")

print("\n" + "=" * 50)
print("SOLUTION 3: Relationships")
print("=" * 50)

course1 = Course(title="Python 101", instructor="Dr. Smith", credits=3)
course2 = Course(title="Web Dev", instructor="Dr. Jones", credits=4)
session.add_all([course1, course2])
session.commit()

student = session.query(Student).filter(Student.name == "Alice").first()
student.courses.append(course1)
student.courses.append(course2)
session.commit()
print(f"✓ Assigned {len(student.courses)} courses to Alice")

print("\n" + "=" * 50)
print("SOLUTION 4: Complex Queries")
print("=" * 50)

courses = session.query(Course).order_by(Course.credits).all()
print(f"✓ Courses ordered by credits: {[c.title for c in courses]}")

courses_paginated = session.query(Course).limit(1).offset(0).all()
print(f"✓ Paginated (limit 1): {len(courses_paginated)} course")

print("\n" + "=" * 50)
print("SOLUTION 5: Aggregation")
print("=" * 50)

from sqlalchemy import func

total_students = session.query(func.count(Student.id)).scalar()
total_credits = session.query(func.sum(Course.credits)).scalar()
print(f"✓ Total students: {total_students}")
print(f"✓ Total credits: {total_credits}")

print("\n" + "=" * 50)
print("SOLUTION 6: Transactions")
print("=" * 50)

try:
    student3 = Student(name="Charlie", email="charlie@uni.edu")
    course3 = Course(title="Database", instructor="Dr. Brown", credits=3)
    session.add(student3)
    session.add(course3)
    session.commit()
    print("✓ Transaction committed successfully")
except Exception as e:
    session.rollback()
    print(f"✗ Transaction rolled back: {e}")

print("\n" + "=" * 50)
print("SOLUTION 7: Session Management")
print("=" * 50)

# Proper session management
with Session() as session:
    students = session.query(Student).all()
    print(f"✓ Query executed in context manager: {len(students)} students")

print("✓ Session closed properly")

print("\n" + "=" * 50)
print("All solutions completed")
print("=" * 50)
