from database import engine, SessionLocal, Base
from sqlalchemy.orm import Session
from fastapi import FastAPI,HTTPException,Depends
import models
from schemas import UserCreate, UserResponse
import curd

models.Base.metadata.create_all(bind=engine)
app = FastAPI()  

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create the user
@app.post("/users", response_model = UserResponse, status_code=201)
def create_user(user:UserCreate,db:Session=Depends(get_db)):
    existing = curd.get_user_by_email(db, email=user.email)
    if existing:
        raise HTTPException(status_code=400,detail="Email id already registered")
    return curd.create_user(db=db,user=user)

# get the all user
@app.get("/users", response_model = list[UserResponse])
def get_all_users(db:Session=Depends(get_db)):
    return curd.get_all_users(db)

# get the specify user
@app.get("/users/{user_id}", response_model = UserResponse)
def get_user(user_id:int, db:Session=Depends(get_db)):
    db_user = curd.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

# Update the User
@app.put("/users/{user_id}", response_model = UserResponse)
def update_user(user_id:int,user:UserCreate,db:Session=Depends(get_db)):
    db_user = curd.update_user(db, user_id, user_data=user)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@app.delete("/users/{user_id}")
def delete_user(user_id:int, db:Session=Depends(get_db)):
    db_user = curd.delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User is not found")

    return {"message": "User deleted Sucessfully", "user_id":user_id}
