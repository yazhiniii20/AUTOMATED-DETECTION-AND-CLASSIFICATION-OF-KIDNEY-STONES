from fastapi import FastAPI, UploadFile, File, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from . import models, database, ml_engine, auth, report_generator, schemas
from .database import engine, SessionLocal
import shutil
import os
from datetime import datetime, timedelta

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Kidney Disease Prediction API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://127.0.0.1:5173", "http://127.0.0.1:5174"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Auth Setup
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
        payload = auth.jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except auth.JWTError:
        raise credentials_exception
    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# --- Auth Endpoints ---

@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        # Check if user exists
        if db.query(models.User).filter(models.User.email == user.email).first():
            raise HTTPException(status_code=400, detail="Email already registered")
        
        print(f"Hashing password for {user.email}...")
        hashed_pw = auth.get_password_hash(user.password[:72])
        print("Password hashed successfully")
        
        new_user = models.User(
            email=user.email,
            hashed_password=hashed_pw,
            full_name=user.full_name,
            age=user.age,
            gender=user.gender
        )
        db.add(new_user)
        db.commit()
        print("User committed to database")
        return {"message": "User created successfully"}
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"ERROR IN REGISTER: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me")
async def read_users_me(current_user: models.User = Depends(get_current_user)):
    return {
        "email": current_user.email,
        "full_name": current_user.full_name,
        "age": current_user.age,
        "gender": current_user.gender
    }

# --- Analysis Endpoints ---

@app.post("/analyze")
async def analyze_image(
    file: UploadFile = File(...), 
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Save file
    file_location = f"{UPLOAD_DIR}/{datetime.now().timestamp()}_{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Run ML Inference - Get diagnosis from the new kidney_model.keras
    diagnosis, confidence = ml_engine.ml_engine.predict_diagnosis(file_location)
    is_present = diagnosis != "Normal"
    
    # Get recommendations based on diagnosis
    recommendations = ml_engine.ml_engine.get_recommendations(diagnosis)
    
    # Get details for ALL diagnoses (including Normal)
    details = ml_engine.ml_engine.classify_stone_details(file_location, diagnosis)
    
    scan_data = {
        "user_id": current_user.id,
        "image_path": file_location,
        "stone_present": "Present" if is_present else "Absent",
        "confidence_score": confidence,
        "stone_type": details["type"],
        "stone_size": details["size"],
        "stone_location": details["location"],
        "severity": details["severity"],
        "risk_score": details["risk_score"]
    }
    
    result = {
        "stone_present": is_present,
        "confidence": confidence,
        "file_path": file_location,
        "diagnosis": diagnosis,
        "recommendations": recommendations,
        "details": details
    }
    
    if is_present:
        # Generate segmentation and heatmap only for abnormal cases
        segmentation = ml_engine.ml_engine.segment_stone(file_location)
        
        # Generate Heatmap
        heatmap_path = f"{file_location}_heatmap.png"
        ml_engine.ml_engine.generate_heatmap(file_location, heatmap_path)
        
        # Generate Segmentation Image
        segmentation_path = f"{file_location}_segmentation.png"
        ml_engine.ml_engine.generate_segmentation_image(file_location, segmentation, segmentation_path)
        
        scan_data["heatmap_path"] = heatmap_path
        
        result.update({
            "segmentation": segmentation,
            "heatmap_path": heatmap_path,
            "segmentation_path": segmentation_path
        })
        
    db_scan = models.Scan(**scan_data)
    db.add(db_scan)
    db.commit()
    db.refresh(db_scan)
    
    result["id"] = db_scan.id
    return result

@app.get("/metrics")
def get_metrics(db: Session = Depends(get_db)):
    from sqlalchemy import func
    
    total_scans = db.query(models.Scan).count()
    stones_detected = db.query(models.Scan).filter(models.Scan.stone_present == "Present").count()
    
    # Calculate average confidence
    avg_confidence = 0.0
    if total_scans > 0:
        avg_confidence = db.query(func.avg(models.Scan.confidence_score)).scalar() or 0.0
        
    return {
        "total_scans": total_scans,
        "stones_detected": stones_detected,
        "accuracy": avg_confidence
    }

@app.get("/history")
def get_history(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    scans = db.query(models.Scan).filter(models.Scan.user_id == current_user.id).order_by(models.Scan.upload_date.desc()).all()
    return scans

@app.get("/report/{scan_id}")
def get_report(scan_id: int, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    scan = db.query(models.Scan).filter(models.Scan.id == scan_id, models.Scan.user_id == current_user.id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
        
    report_path = f"{UPLOAD_DIR}/report_{scan_id}.pdf"
    report_generator.generate_report(scan, current_user, report_path)
    
    return FileResponse(report_path, media_type='application/pdf', filename="KidneySense.pdf")

# Serve static files (images)
from fastapi.staticfiles import StaticFiles
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
