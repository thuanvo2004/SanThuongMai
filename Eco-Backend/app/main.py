from fastapi import FastAPI
from .api.v1.auth import auth
from app.db.base import Base
from app.db.session import engine


# Tạo bảng trong DB
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Mini E-commerce API")



# Đăng ký router
app.include_router(auth.router, prefix="/api/v1")



