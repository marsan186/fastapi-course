from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,EmailStr
import random
import uvicorn
 
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all LAN devices to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

user_db={}

class UserDataTypes(BaseModel):
    name: str
    email: EmailStr
    age: int

# get the information all users
@app.get("/users")
async def get_all_users():
    return user_db

# get the information specify user
@app.get("/users/{user_id}")
async def get_specify_users(user_id: int):
    user = user_db.get(user_id)
    if not user:
       raise HTTPException(status_code=404, detail="User not found")

    return user

# create the User data
@app.post("/users")
async def create_user(userData: UserDataTypes, status_code=201):
    user_id = random.randint(1000,9999)
    user_db[user_id] = userData
    return {"message": "User hase  been created sucessfully!", "user_id":user_id,"user":userData}

# Update the user data by user id
@app.put("/user/{user_id}")
async def update_user(user_id:int, userData:UserDataTypes):
    if user_id not in user_db:
        raise HTTPException(status_code=404, detail="User not found")

    user_db[user_id] = userData

    return {"message": "User has been updated successfully!", "user_id":user_id,"user_data": userData}

if __name__ == "__main__":
    uvicorn.run("main:app", host="192.168.1.13", port=8000, reload=True)


@app.delete("/user/{user_id}")
async def delete_user(user_id: int):
    if(user_id not in user_db):
        raise HTTPException(status_code=404, detail="User not found")

    del user_db[user_id]
    return {"message": "User is deleted sucessfully"}


