from datetime import datetime

def user_document(data: dict):
    return {
        "name": data["name"],
        "email": data["email"],
        "password": data["password"],
        "profile": data.get("profile"),
        "created_at": datetime.utcnow()
    }
