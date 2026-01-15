from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TransactionResponse(BaseModel):
    id: str
    type: str
    amount: float
    balance_after: float
    to_user: Optional[str] = None
    created_at: datetime
