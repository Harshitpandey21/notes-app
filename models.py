from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Table, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid # import uuid
from database import Base # import Base 


def generate_uuid():
    return str(uuid.uuid4()) # generate uuid function

shared_notes = Table(
    "shared_notes", # shared notes
    Base.metadata, # metadata
    Column("user_id", String, ForeignKey("users.id"), primary_key=True), # user id column
    Column("note_id", String, ForeignKey("notes.id"), primary_key=True), # note id column
)


class User(Base): # class user 
    __tablename__ = "users" # table name = users

    id = Column(String, primary_key=True, default=generate_uuid) # id
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False) # hashed password
    created_at = Column(DateTime(timezone=True), server_default=func.now()) # created at

    notes = relationship("Note", back_populates="owner", cascade="all, delete-orphan")
    shared_notes = relationship("Note", secondary=shared_notes, back_populates="shared_with")


class Note(Base): # Note class
    __tablename__ = "notes" # table name 

    id = Column(String, primary_key=True, default=generate_uuid) # id
    title = Column(String, nullable=False) # title
    content = Column(Text, nullable=False) # content
    owner_id = Column(String, ForeignKey("users.id"), nullable=False) # owner id
    is_pinned = Column(Boolean, default=False, nullable=False)# is pinned
    created_at = Column(DateTime(timezone=True), server_default=func.now())# created at
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())# updated at

    owner = relationship("User", back_populates="notes") #owner
    shared_with = relationship("User", secondary=shared_notes, back_populates="shared_notes") # shared with 
