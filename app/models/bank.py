from datetime import datetime
from bson import ObjectId

def bank_document(user_id: ObjectId):
    return {
        "user_id": user_id,   # ✅ ObjectId hi rehna chahiye
        "balance": 0,
        "created_at": datetime.utcnow()
    }
