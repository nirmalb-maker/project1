from sqlalchemy import Column, Integer, String, Float
from database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    city = Column(String, index=True)
    listing_type = Column(String, index=True) # "Rent" or "Buy"
    property_type = Column(String, index=True) # "Flat" or "House"
    price = Column(Float, index=True)
    image_url = Column(String) # For a basic mock image
