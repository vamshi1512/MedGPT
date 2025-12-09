from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="clinician")
    created_at = Column(DateTime, default=datetime.utcnow)

    audit_logs = relationship("AuditLog", back_populates="user")

class PatientNote(Base):
    __tablename__ = "patient_notes"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String(64), index=True)
    raw_text = Column(Text, nullable=False)
    redacted_text = Column(Text, nullable=False)
    summary = Column(Text)
    triage_level = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    action = Column(String(255))
    timestamp = Column(DateTime, default=datetime.utcnow)
    details = Column(Text)

    user = relationship("User", back_populates="audit_logs")

class EvaluationResult(Base):
    __tablename__ = "evaluation_results"

    id = Column(Integer, primary_key=True, index=True)
    note_id = Column(Integer, ForeignKey("patient_notes.id"))
    metric_name = Column(String(100))
    score = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
