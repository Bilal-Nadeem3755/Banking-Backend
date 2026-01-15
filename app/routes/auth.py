from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from bson import ObjectId

from app.database import db
from app.schemas.user import UserSignupSchema
from app.utils.password import hash_password, verify_password
from app.utils.jwt import create_access_token
from app.models.user import user_document
from app.models.bank import bank_document

router = APIRouter(prefix="/auth", tags=["Auth"])


# =========================
# SIGNUP API
# =========================
@router.post("/signup", status_code=201)
def signup(payload: UserSignupSchema):

    # 1️⃣ Email already exist check
    existing_user = db.users.find_one({"email": payload.email})
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # 2️⃣ Password hash
    hashed_password = hash_password(payload.password)

    # 3️⃣ User insert
    user_data = payload.dict()
    user_data["password"] = hashed_password

    user_result = db.users.insert_one(user_document(user_data))
    user_id = ObjectId(user_result.inserted_id)
  # ✅ ObjectId

    # 4️⃣ Bank account auto create (CORRECT)
    bank_data = bank_document(user_id)
    db.banks.insert_one(bank_data)

    return {
        "message": "User registered successfully",
        "user_id": str(user_id)
    }


# =========================
# LOGIN API
# =========================
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    email = form_data.username
    password = form_data.password

    # 1️⃣ User find
    user = db.users.find_one({"email": email})
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 2️⃣ Password verify
    if not verify_password(password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # 3️⃣ JWT token
    access_token = create_access_token(
        data={
            "user_id": str(user["_id"]),
            "email": user["email"]
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
