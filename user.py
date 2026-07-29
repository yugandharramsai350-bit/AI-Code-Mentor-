from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    email = Column(String(160), unique=True, nullable=False, index=True)
    hashed_password = Column(String(256), nullable=False)
    avatar_url = Column(String(512), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    progress = relationship("Progress", back_populates="user", uselist=False, cascade="all, delete-orphan")
    quiz_history = relationship("QuizHistory", back_populates="user", cascade="all, delete-orphan")
    code_history = relationship("CodeHistory", back_populates="user", cascade="all, delete-orphan")
    bug_history = relationship("BugHistory", back_populates="user", cascade="all, delete-orphan")
    generated_code_history = relationship("GeneratedCodeHistory", back_populates="user", cascade="all, delete-orphan")
