from fastapi import APIRouter, Depends, HTTPException, Security
from sqlalchemy.orm import Session
from models import UserProfile
from schemas import UserProfileCreate, UserProfileUpdate, UserProfileResponse
from database import get_db
from middleware.auth_middleware import verify_token  # updated middleware

router = APIRouter()

# CREATE USER
@router.post("/", response_model=UserProfileResponse, summary="Create a new user")
def create_user(
    profile: UserProfileCreate,
    db: Session = Depends(get_db),
    token: dict = Security(verify_token)
):
    db_user = db.query(UserProfile).filter(UserProfile.email == profile.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="User already exists")
    new_profile = UserProfile(**profile.dict())
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile

# GET ALL USERS
@router.get("/", response_model=list[UserProfileResponse], summary="Get all users")
def get_all_users(
    db: Session = Depends(get_db),
    token: dict = Security(verify_token)
):
    return db.query(UserProfile).all()

# GET SINGLE USER
@router.get("/{user_id}", response_model=UserProfileResponse, summary="Get user by ID")
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    token: dict = Security(verify_token)
):
    user = db.get(UserProfile, user_id)  # SQLAlchemy v2 preferred
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# UPDATE USER
@router.put("/{user_id}", response_model=UserProfileResponse, summary="Update user by ID")
def update_user(
    user_id: int,
    profile: UserProfileUpdate,
    db: Session = Depends(get_db),
    token: dict = Security(verify_token)
):
    user = db.get(UserProfile, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    for field, value in profile.dict(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

# DELETE USER
@router.delete("/{user_id}", summary="Delete user by ID")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    token: dict = Security(verify_token)
):
    user = db.get(UserProfile, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"detail": "User deleted"}
