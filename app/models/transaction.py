from datetime import datetime
from bson import ObjectId

def transaction_document(
    *,
    user_id: ObjectId,
    tx_type: str,          # deposit | withdraw | transfer
    amount: int,
    balance_after: int,
    to_user: ObjectId | None = None
):
    return {
        "user_id": user_id,
        "type": tx_type,
        "amount": amount,
        "balance_after": balance_after,
        "to_user": to_user,
        "created_at": datetime.utcnow()
    }
