from datetime import date
from pydantic import BaseModel, EmailStr
from typing import Optional


class ContactBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    birthday: Optional[date] = None
    extra: Optional[str] = None


class ContactCreate(ContactBase):
    # schema for creating new contact
    pass


class ContactUpdate(BaseModel):
    # schema for updating contact (all fields optional)
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    birthday: Optional[date] = None
    extra: Optional[str] = None


class ContactOut(ContactBase):
    # schema for returning contact with ID
    id: int

    class Config:
        orm_mode = True  # allow SQLAlchemy objects
