from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Profile info
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    medical_history = Column(String, nullable=True) # JSON string or simple text
    
    scans = relationship("Scan", back_populates="owner")

class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id")) # Changed from patient_id to user_id
    image_path = Column(String)
    upload_date = Column(DateTime, default=datetime.utcnow)
    
    # Analysis results
    stone_present = Column(String) # "Present" or "Absent"
    stone_type = Column(String, nullable=True)
    stone_size = Column(String, nullable=True)
    stone_location = Column(String, nullable=True)
    confidence_score = Column(Float, nullable=True)
    
    # Enhanced Metrics
    severity = Column(String, nullable=True) # Mild, Moderate, Severe
    risk_score = Column(Float, nullable=True) # 0.0 to 1.0
    heatmap_path = Column(String, nullable=True)
    
    owner = relationship("User", back_populates="scans")
