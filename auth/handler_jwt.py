from jose import jwt 
from datetime import datetime, timedelta

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"

def create_token(data: dict,expires_in_minutes: int= 30):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_in_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY,algorithm=ALGORITHM)

def verify_token(token:str):
    try:
        payload= jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except Exception:
        return None
