from typing import Dict

def individual_serial(user) -> Dict:
    return{
        "id": str(user["_id"]),
        "username" : user["username"],
        "email" : user["email"],
        # "password" : user["password"],
        "logged_in": user["logged_in"]
    }

def list_serial(users) -> list:
    return[individual_serial(user) for user in users]