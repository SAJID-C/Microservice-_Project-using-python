from fastapi import FastAPI
from database import Base, engine
from routes.user_routes import router

app = FastAPI(title="User Service")
Base.metadata.create_all(bind=engine)
app.include_router(router, prefix="/users", tags=["User Management"])
