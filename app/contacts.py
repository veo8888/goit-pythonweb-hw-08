from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from . import schemas, crud
from .database import get_db

router = APIRouter(prefix="/contacts", tags=["contacts"])


# create contact
@router.post("/", response_model=schemas.ContactOut)
def create_contact(contact_in: schemas.ContactCreate, db: Session = Depends(get_db)):
    return crud.create_contact(db, contact_in)


# list contacts with optional search
@router.get("/", response_model=List[schemas.ContactOut])
def list_contacts(
    q: str | None = Query(None),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_contacts(db, skip=skip, limit=limit, q=q)


# get single contact
@router.get("/{contact_id}", response_model=schemas.ContactOut)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    c = crud.get_contact(db, contact_id)
    if not c:
        raise HTTPException(status_code=404, detail="Contact not found")
    return c


# update contact partially
@router.patch("/{contact_id}", response_model=schemas.ContactOut)
def patch_contact(
    contact_id: int, changes: schemas.ContactUpdate, db: Session = Depends(get_db)
):
    c = crud.get_contact(db, contact_id)
    if not c:
        raise HTTPException(status_code=404, detail="Contact not found")
    return crud.update_contact(db, c, changes.dict(exclude_unset=True))


# delete contact
@router.delete("/{contact_id}")
def remove_contact(contact_id: int, db: Session = Depends(get_db)):
    c = crud.get_contact(db, contact_id)
    if not c:
        raise HTTPException(status_code=404, detail="Contact not found")
    crud.delete_contact(db, c)
    return {"ok": True}


# upcoming birthdays
@router.get("/birthdays/upcoming", response_model=List[schemas.ContactOut])
def upcoming_birthdays(days: int = 7, db: Session = Depends(get_db)):
    return crud.get_upcoming_birthdays(db, days=days)
