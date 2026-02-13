from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

import models, schemas
from database import SessionLocal, engine
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for dev simplicity
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/properties/", response_model=schemas.Property)
def create_property(property: schemas.PropertyCreate, db: Session = Depends(get_db)):
    db_property = models.Property(**property.dict())
    db.add(db_property)
    db.commit()
    db.refresh(db_property)
    return db_property

@app.get("/properties/", response_model=List[schemas.Property])
def read_properties(
    skip: int = 0,
    limit: int = 100,
    city: Optional[str] = None,
    listing_type: Optional[str] = None,
    property_type: Optional[str] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Property)

    if city:
        query = query.filter(models.Property.city == city)
    if listing_type:
        query = query.filter(models.Property.listing_type == listing_type)
    if property_type:
        query = query.filter(models.Property.property_type == property_type)
    if max_price:
        query = query.filter(models.Property.price <= max_price)

    return query.offset(skip).limit(limit).all()

@app.get("/search-options")
def get_search_options():
    return {
        "cities": ["Bangalore", "Mumbai"],
        "listing_types": ["Rent", "Buy"],
        "property_types": ["Flat", "House"]
    }
