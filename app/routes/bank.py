from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId

from app.database import db
from app.utils.auth import get_current_user
from app.schemas.bank import (
    BalanceResponse,
    DepositRequest,
    DepositResponse,
    WithdrawRequest,
    WithdrawResponse,
    TransferRequest,
    TransferResponse,
)
from app.schemas.transaction import TransactionResponse
from app.models.transaction import transaction_document

router = APIRouter(prefix="/bank", tags=["Bank"])


# =========================
# HELPER
# =========================
def get_bank_or_404(user_id: ObjectId):
    bank = db.banks.find_one({"user_id": user_id})
    if bank is None:
        raise HTTPException(status_code=404, detail="Bank account not found")
    return bank


# =========================
# GET BALANCE
# =========================
@router.get("/balance", response_model=BalanceResponse)
def get_balance(current_user=Depends(get_current_user)):
    user_id = ObjectId(current_user["_id"])
    bank = get_bank_or_404(user_id)
    return {"balance": bank["balance"]}


# =========================
# DEPOSIT
# =========================
@router.post("/deposit", response_model=DepositResponse)
def deposit_money(payload: DepositRequest, current_user=Depends(get_current_user)):
    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")

    user_id = ObjectId(current_user["_id"])
    bank = get_bank_or_404(user_id)

    db.banks.update_one(
        {"_id": bank["_id"]},
        {"$inc": {"balance": payload.amount}}
    )

    updated_bank = get_bank_or_404(user_id)

    db.transactions.insert_one(
        transaction_document(
            user_id=user_id,
            tx_type="deposit",
            amount=payload.amount,
            balance_after=updated_bank["balance"]
        )
    )

    return {
        "message": "Deposit successful",
        "new_balance": updated_bank["balance"]
    }


# =========================
# WITHDRAW
# =========================
@router.post("/withdraw", response_model=WithdrawResponse)
def withdraw_money(payload: WithdrawRequest, current_user=Depends(get_current_user)):
    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")

    user_id = ObjectId(current_user["_id"])
    bank = get_bank_or_404(user_id)

    if bank["balance"] < payload.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    db.banks.update_one(
        {"_id": bank["_id"]},
        {"$inc": {"balance": -payload.amount}}
    )

    updated_bank = get_bank_or_404(user_id)

    db.transactions.insert_one(
        transaction_document(
            user_id=user_id,
            tx_type="withdraw",
            amount=payload.amount,
            balance_after=updated_bank["balance"]
        )
    )

    return {
        "message": "Withdraw successful",
        "remaining_balance": updated_bank["balance"]
    }


# =========================
# TRANSFER
# =========================
@router.post("/transfer", response_model=TransferResponse)
def transfer_money(payload: TransferRequest, current_user=Depends(get_current_user)):
    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")

    sender_id = ObjectId(current_user["_id"])
    sender_bank = get_bank_or_404(sender_id)

    if sender_bank["balance"] < payload.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    receiver_user = db.users.find_one({"email": payload.to_email})
    if receiver_user is None:
        raise HTTPException(status_code=404, detail="Receiver not found")

    receiver_id = ObjectId(receiver_user["_id"])

    if receiver_id == sender_id:
        raise HTTPException(status_code=400, detail="Cannot transfer to yourself")

    receiver_bank = get_bank_or_404(receiver_id)

    db.banks.update_one(
        {"_id": sender_bank["_id"]},
        {"$inc": {"balance": -payload.amount}}
    )

    db.banks.update_one(
        {"_id": receiver_bank["_id"]},
        {"$inc": {"balance": payload.amount}}
    )

    updated_sender = get_bank_or_404(sender_id)

    db.transactions.insert_one(
        transaction_document(
            user_id=sender_id,
            tx_type="transfer",
            amount=payload.amount,
            balance_after=updated_sender["balance"],
            to_user=receiver_id
        )
    )

    return {
        "message": "Transfer successful",
        "remaining_balance": updated_sender["balance"]
    }

@router.get("/transactions", response_model=list[TransactionResponse])
def get_transactions(current_user=Depends(get_current_user)):
    user_id = ObjectId(current_user["_id"])

    transactions = db.transactions.find(
        {"user_id": user_id}
    ).sort("created_at", -1)

    result = []
    for tx in transactions:
        result.append({
            "id": str(tx["_id"]),
            "type": tx["type"],   # ✅ FIX: tx_type ❌ → type ✅
            "amount": tx["amount"],
            "balance_after": tx["balance_after"],
            "to_user": str(tx["to_user"]) if tx.get("to_user") else None,
            "created_at": tx["created_at"],
        })

    return result
