# from typing import Optional
# from pydantic import BaseModel, EmailStr, Field, validator

# class UserBase(BaseModel):
#     email: EmailStr
#     is_active: Optional[bool] = True
#     is_superuser: Optional[bool] = False
#     is_verified: Optional[bool] = False

# class UserCreate(UserBase):
#     password: str = Field(..., min_length=1)
    
#     @validator('password')
#     def validate_password(cls, value):
#         if len(value) < 3:
#             raise ValueError('Password must be at least 3 characters long')
#         return value

# class UserRead(UserBase):
#     id: int

#     class Config:
#         from_attributes = True

# class UserUpdate(UserBase):
#     password: Optional[str] = None
#     email: Optional[EmailStr] = None
    
#     @validator('password')
#     def validate_password(cls, value):
#         if value is not None and len(value) < 3:
#             raise ValueError('Password must be at least 3 characters long')
#         return value
from fastapi_users import schemas


class UserRead(schemas.BaseUser[int]):
    pass


class UserCreate(schemas.BaseUserCreate):
    pass


class UserUpdate(schemas.BaseUserUpdate):
    pass