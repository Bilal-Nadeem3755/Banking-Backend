from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "BankingBackend"
    DEBUG: bool = False          # 🔥 YE LINE ADD KARO
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    MONGO_URI: str

    class Config:
        env_file = ".env"

settings = Settings() # type: ignore
