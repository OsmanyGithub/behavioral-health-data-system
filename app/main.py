from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import Base, engine, SessionLocal
from app import models, schemas

# Create all tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(title="Behavioral Health Data Management System")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --------------------
# Consumer Endpoints
# --------------------
@app.post("/consumers/")
def create_consumer(consumer: schemas.ConsumerCreate, db: Session = Depends(get_db)):
    db_consumer = models.Consumer(**consumer.dict())
    db.add(db_consumer)
    db.commit()
    db.refresh(db_consumer)
    return db_consumer

@app.post("/verify-eligibility/{consumer_id}")
def verify_eligibility(consumer_id: int, db: Session = Depends(get_db)):
    consumer = db.query(models.Consumer).get(consumer_id)
    if not consumer:
        raise HTTPException(status_code=404, detail="Consumer not found")

    # Simulated Medicaid verification
    if consumer.medicaid_id.startswith("WA"):
        consumer.eligibility_verified = True
        db.commit()
        return {"status": "Eligible"}
    else:
        return {"status": "Not Eligible"}

# --------------------
# Authorization Endpoints
# --------------------
@app.post("/authorizations/")
def create_authorization(auth: schemas.AuthorizationCreate, db: Session = Depends(get_db)):
    consumer = db.query(models.Consumer).get(auth.consumer_id)
    if not consumer or not consumer.eligibility_verified:
        raise HTTPException(status_code=400, detail="Eligibility not verified")

    db_auth = models.Authorization(**auth.dict(), approved=True)
    db.add(db_auth)
    db.commit()
    db.refresh(db_auth)
    return db_auth

# --------------------
# Service Entry Endpoints
# --------------------
@app.post("/services/")
def log_service(service: schemas.ServiceCreate, db: Session = Depends(get_db)):
    db_service = models.ServiceEntry(**service.dict())
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return db_service
