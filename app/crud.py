from sqlalchemy import select, or_
from sqlalchemy.orm import Session
from datetime import date, timedelta
from . import models, schemas


def create_contact(db: Session, contact_in: schemas.ContactCreate) -> models.Contact:
    # create and return new contact
    db_obj = models.Contact(**contact_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def get_contact(db: Session, contact_id: int):
    # get contact by ID
    return db.get(models.Contact, contact_id)


def get_contacts(db: Session, skip: int = 0, limit: int = 100, q: str | None = None):
    # get list of contacts with optional search
    stmt = select(models.Contact).offset(skip).limit(limit)
    if q:
        like_q = f"%{q}%"
        stmt = (
            select(models.Contact)
            .where(
                or_(
                    models.Contact.first_name.ilike(like_q),
                    models.Contact.last_name.ilike(like_q),
                    models.Contact.email.ilike(like_q),
                )
            )
            .offset(skip)
            .limit(limit)
        )
    return db.scalars(stmt).all()


def update_contact(db: Session, contact: models.Contact, changes: dict):
    # update contact fields
    for key, value in changes.items():
        setattr(contact, key, value)
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


def delete_contact(db: Session, contact: models.Contact):
    # delete contact
    db.delete(contact)
    db.commit()
    return None


def get_upcoming_birthdays(db: Session, days: int = 7):
    # get contacts with birthdays in next N days
    today = date.today()
    end = today + timedelta(days=days)
    contacts = db.scalars(select(models.Contact)).all()
    result = []
    for c in contacts:
        if not c.birthday:
            continue
        b = c.birthday.replace(year=today.year)
        if today <= b <= end:
            result.append(c)
    return result
