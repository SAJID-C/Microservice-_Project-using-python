from pydantic import BaseModel

class UserProfileCreate(BaseModel):
    name: str
    email: str
    role: str

class UserProfileUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    role: str | None = None

class UserProfileResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str

    class Config:
        from_attributes = True  # Pydantic v2 replacement for orm_mode
