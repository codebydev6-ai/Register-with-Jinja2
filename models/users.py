from pydantic import BaseModel, EmailStr, Field, SecretStr
from typing import  Annotated

class UserRegister(BaseModel):    
    
    username : Annotated[str, Field(...,description="Enter the user name")]
    email : Annotated[EmailStr, Field(...,description="Enter the email of the user")]
    password : Annotated[str , Field(..., description="Enter the password")]
    logged_in : Annotated[bool ,  Field(...,description="user logged in or not? ")]



class UserLogin(BaseModel):
    email : Annotated[EmailStr, Field(..., description="enter the email of the user")]
    password : Annotated[SecretStr, Field(..., description="Enter your password")]
