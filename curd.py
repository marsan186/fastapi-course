from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate

# 1. Read a single record by ID
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

# 1. Read a single record by email
def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

# 2. Read multiple records with pagination
def get_all_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

# 3. Create a new record
def create_user(db: Session, user: UserCreate):
    db_user = User(
        name = user.name,
        email = user.email,
        hashed_password = user.password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# 4. Delete a record
def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if(db_user is None):
        return None

    db.delete(db_user)
    db.commit()
    return db_user

# 5. Update the record
def update_user(db: Session, user_id: int, user_data: UserCreate):
    db_user = db.query(User).filter(User.id == user_id).first()
    if(db_user is None):
        return None

    db_user.name = user_data.name 
    db_user.email = user_data.email
    db_user.hashed_password = user_data.password
    db.commit()
    db.refresh(db_user)
    return db_user