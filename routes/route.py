from fastapi import APIRouter,HTTPException


from models.users import UserRegister
from models.users import UserLogin
from config.database import collection_name
from schema.schemas import list_serial
from bson import ObjectId
from auth.handler_jwt import create_token
from utlis.password import hash_password, verify_password

router = APIRouter()

#  get request 
@router.get("/")
async def get_users():
    users = list_serial(collection_name.find())
    return users

#  post request

@router.post("/")
async def post_user(user: UserRegister):
    # user.password = hash_password(user.password.get_secret_value())
    hashed_pwd = hash_password(user.password)
    # collection_name.insert_one(user.model_dump())
    user_dict = user.model_dump()
    user_dict["password"] = hashed_pwd

    collection_name.insert_one(user_dict)
    return {"message": "User created successfully"}

# put request
@router.put("/{id}")
async def update_user(id: str, user: UserRegister):
    # user.password = hash_password(user.password.get_secret_value())
    hashed_pwd = hash_password(user.password)
    user_dict = user.model_dump()
    user_dict["password"] = hashed_pwd
    collection_name.find_one_and_update({"_id": ObjectId(id)}, {"$set" : user.model_dump()})
    return {"message": "User updated successfully"}



#  delete request
@router.delete("/{id}")
async def delete_user(id: str):
    collection_name.find_one_and_delete({"_id": ObjectId(id)})
    return {"message": "User deleted successfully"}



# login post

@router.post("/login")
async def login_user(user : UserLogin):
    # print(f"Login attempt from: {user.email}")
    # return {"message": f"Login requested for {user.email}"}
    db_user = collection_name.find_one({"email":user.email})
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # if user.password != db_user["password"]:
    #     return{"error": "Invalid email or password"}
    if not verify_password(user.password.get_secret_value(), db_user["password"]):
        raise HTTPException(status_code=500, detail="Stored password hash is invalid. Please re-register.")
    print("DB user:", db_user)
    print("Plain password:", user.password.get_secret_value())
    print("Stored hash:", db_user["password"])
    
    token = create_token({"email": user.email})
    return{"access_token": token, "token_type" :"bearer"}
        
