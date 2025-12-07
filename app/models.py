from sqlalchemy import Column, Integer, String, Date
from .database import Base


class Contact(Base):
    """SQLAlchemy model for contacts"""

    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)  # primary key
    first_name = Column(String(100), nullable=False, index=True)
    last_name = Column(String(100), nullable=False, index=True)
    email = Column(String(255), nullable=False, unique=True, index=True)
    phone = Column(String(50), nullable=True)
    birthday = Column(Date, nullable=True)
    extra = Column(String(500), nullable=True)  # optional extra info
