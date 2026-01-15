from pydantic import BaseModel, Field


# =========================
# BALANCE
# =========================
class BalanceResponse(BaseModel):
    balance: int


# =========================
# TRANSFER
# =========================
class TransferRequest(BaseModel):
    to_email: str = Field(
        ...,
        json_schema_extra={"example": "user2@gmail.com"}
    )
    amount: int = Field(
        ...,
        gt=0,
        json_schema_extra={"example": 500}
    )


class TransferResponse(BaseModel):
    message: str
    remaining_balance: int


# =========================
# DEPOSIT
# =========================
class DepositRequest(BaseModel):
    amount: int = Field(
        ...,
        gt=0,
        json_schema_extra={"example": 1000}
    )


class DepositResponse(BaseModel):
    message: str
    new_balance: int

# =========================
# WITHDRAW REQUEST
# =========================
class WithdrawRequest(BaseModel):
    amount: int = Field(..., gt=0, le=100000)

# =========================
# WITHDRAW RESPONSE
# =========================
class WithdrawResponse(BaseModel):
    message: str
    remaining_balance: int
