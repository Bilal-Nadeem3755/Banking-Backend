from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from app.routes import auth, user, bank

app = FastAPI(title="Banking Backend API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React frontend
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(auth.router)
app.include_router(user.router)
app.include_router(bank.router)

