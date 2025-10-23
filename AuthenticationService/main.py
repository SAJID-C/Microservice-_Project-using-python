from fastapi import FastAPI
from database import Base, engine
from models import User
from routes.auth_routes import router



app = FastAPI(title="Authentication Service")

Base.metadata.create_all(bind=engine)
app.include_router(router, prefix="/auth", tags=["Authentication"])
