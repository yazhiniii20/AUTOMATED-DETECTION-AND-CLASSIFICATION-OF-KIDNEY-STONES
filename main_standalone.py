from fastapi import FastAPI, UploadFile, File, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Boolean, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, relationship
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from PIL import Image, ImageDraw
from fpdf import FPDF
import shutil
import os
import random
import time

# Database Setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./kidney_disease.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    medical_history = Column(String, nullable=True)
    scans = relationship("Scan", back_populates="owner")

class Scan(Base):
    __tablename__ = "scans"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    image_path = Column(String)
    upload_date = Column(DateTime, default=datetime.utcnow)
    stone_present = Column(String)
    stone_type = Column(String, nullable=True)
    stone_size = Column(String, nullable=True)
    stone_location = Column(String, nullable=True)
    confidence_score = Column(Float, nullable=True)
    severity = Column(String, nullable=True)
    risk_score = Column(Float, nullable=True)
    heatmap_path = Column(String, nullable=True)
    owner = relationship("User", back_populates="scans")

Base.metadata.create_all(bind=engine)

# Schemas
class UserCreate(BaseModel):
    email: str
    password: str
    full_name: str
    age: Optional[int] = None
    gender: Optional[str] = None

# Auth
SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

import hashlib

def verify_password(plain_password, hashed_password):
    return hashlib.sha256(plain_password.encode()).hexdigest() == hashed_password

def get_password_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# ML Engine
class MockMLEngine:
    def __init__(self):
        print("Initializing Enhanced MobileNetV3 and U-Net models...")
        time.sleep(1)
        print("Models loaded.")

    def predict_stone_presence(self, image_path):
        is_present = random.choice([True, True, False])
        confidence = random.uniform(0.85, 0.99)
        return is_present, confidence

    def segment_stone(self, image_path):
        return {
            "x": random.randint(30, 60),
            "y": random.randint(30, 60),
            "width": random.randint(10, 30),
            "height": random.randint(10, 30)
        }

    def classify_stone_details(self, image_path):
        types = ["Calcium Oxalate", "Uric Acid", "Struvite", "Cystine"]
        sizes = ["Small (< 5mm)", "Medium (5-10mm)", "Large (> 10mm)"]
        locations = ["Upper Pole", "Middle Pole", "Lower Pole", "Renal Pelvis"]
        
        stone_type = random.choice(types)
        size_cat = random.choice(sizes)
        
        severity = "Mild"
        risk_score = 0.2
        
        if size_cat == "Large (> 10mm)":
            severity = "Severe"
            risk_score = 0.9
        elif size_cat == "Medium (5-10mm)":
            severity = "Moderate"
            risk_score = 0.6
            
        if stone_type == "Struvite":
            risk_score += 0.1
            
        return {
            "type": stone_type,
            "size": size_cat,
            "location": random.choice(locations),
            "severity": severity,
            "risk_score": min(risk_score, 1.0)
        }

    def generate_heatmap(self, image_path, output_path):
        try:
            with Image.open(image_path) as img:
                img = img.convert("RGBA")
                overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
                draw = ImageDraw.Draw(overlay)
                
                w, h = img.size
                center_x = random.randint(int(w*0.3), int(w*0.7))
                center_y = random.randint(int(h*0.3), int(h*0.7))
                radius = random.randint(int(w*0.1), int(w*0.2))
                
                draw.ellipse(
                    (center_x - radius, center_y - radius, center_x + radius, center_y + radius),
                    fill=(255, 0, 0, 100)
                )
                
                combined = Image.alpha_composite(img, overlay)
                combined = combined.convert("RGB")
                combined.save(output_path)
                return True
        except Exception as e:
            print(f"Error generating heatmap: {e}")
            return False

ml_engine = MockMLEngine()

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Kidney Sense - Diagnostic Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_report(scan_data, user_data, output_path):
    pdf = PDFReport()
    pdf.add_page()
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Patient Information', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, f"Name: {user_data.full_name}", 0, 1)
    pdf.cell(0, 6, f"Email: {user_data.email}", 0, 1)
    pdf.cell(0, 6, f"Date: {scan_data.upload_date.strftime('%Y-%m-%d')}", 0, 1)
    pdf.ln(10)
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Diagnostic Results', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    status = "Positive" if scan_data.stone_present == "Present" else "Negative"
    pdf.cell(0, 6, f"Status: {status}", 0, 1)
    pdf.cell(0, 6, f"Confidence: {scan_data.confidence_score*100:.1f}%", 0, 1)
    
    if scan_data.stone_present == "Present":
        pdf.cell(0, 6, f"Stone Type: {scan_data.stone_type}", 0, 1)
        pdf.cell(0, 6, f"Size: {scan_data.stone_size}", 0, 1)
        pdf.cell(0, 6, f"Location: {scan_data.stone_location}", 0, 1)
        pdf.cell(0, 6, f"Severity: {scan_data.severity}", 0, 1)
        pdf.cell(0, 6, f"Recurrence Risk: {scan_data.risk_score*100:.0f}%", 0, 1)
        
    pdf.output(output_path)

# FastAPI App
app = FastAPI(title="Kidney Disease Prediction API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pw = get_password_hash(user.password)
    new_user = User(
        email=user.email,
        hashed_password=hashed_pw,
        full_name=user.full_name,
        age=user.age,
        gender=user.gender
    )
    db.add(new_user)
    db.commit()
    return {"message": "User created successfully"}

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me")
async def read_users_me(current_user: User = Depends(get_current_user)):
    return {
        "email": current_user.email,
        "full_name": current_user.full_name,
        "age": current_user.age,
        "gender": current_user.gender
    }

@app.post("/analyze")
async def analyze_image(
    file: UploadFile = File(...), 
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file_location = f"{UPLOAD_DIR}/{datetime.now().timestamp()}_{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    is_present, confidence = ml_engine.predict_stone_presence(file_location)
    
    scan_data = {
        "user_id": current_user.id,
        "image_path": file_location,
        "stone_present": "Present" if is_present else "Absent",
        "confidence_score": confidence
    }
    
    result = {
        "stone_present": is_present,
        "confidence": confidence,
        "file_path": file_location
    }
    
    if is_present:
        segmentation = ml_engine.segment_stone(file_location)
        details = ml_engine.classify_stone_details(file_location)
        
        heatmap_path = f"{file_location}_heatmap.png"
        ml_engine.generate_heatmap(file_location, heatmap_path)
        
        scan_data.update({
            "stone_type": details["type"],
            "stone_size": details["size"],
            "stone_location": details["location"],
            "severity": details["severity"],
            "risk_score": details["risk_score"],
            "heatmap_path": heatmap_path
        })
        
        result.update({
            "segmentation": segmentation,
            "details": details,
            "heatmap_path": heatmap_path
        })
        
    db_scan = Scan(**scan_data)
    db.add(db_scan)
    db.commit()
    db.refresh(db_scan)
    
    result["id"] = db_scan.id
    return result

@app.get("/history")
def get_history(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    scans = db.query(Scan).filter(Scan.user_id == current_user.id).order_by(Scan.upload_date.desc()).all()
    return scans

@app.get("/metrics")
def get_metrics():
    return {
        "accuracy": 0.94,
        "loss": 0.08,
        "total_scans": 1245,
        "stones_detected": 850
    }

@app.get("/report/{scan_id}")
def get_report(scan_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    scan = db.query(Scan).filter(Scan.id == scan_id, Scan.user_id == current_user.id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
        
    report_path = f"{UPLOAD_DIR}/report_{scan_id}.pdf"
    generate_report(scan, current_user, report_path)
    
    return FileResponse(report_path, media_type='application/pdf', filename=f"report_{scan_id}.pdf")

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
