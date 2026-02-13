from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

# Create tables
models.Base.metadata.create_all(bind=engine)

def init_db():
    db = SessionLocal()
    
    # clear existing data
    db.query(models.Property).delete()
    db.commit()

    properties = [
        # Bangalore - Rent
        {"title": "2 BHK Flat in Indiranagar", "city": "Bangalore", "listing_type": "Rent", "property_type": "Flat", "price": 25000, "description": "Spacious 2 BHK flat near metro station.", "image_url": "https://placehold.co/600x400/png?text=Modern+Flat"},
        {"title": "3 BHK House in Koramangala", "city": "Bangalore", "listing_type": "Rent", "property_type": "House", "price": 45000, "description": "Independent house with garden.", "image_url": "https://placehold.co/600x400/png?text=Luxury+House"},
        {"title": "1 BHK Flat in Whitefield", "city": "Bangalore", "listing_type": "Rent", "property_type": "Flat", "price": 15000, "description": "Cozy flat perfect for bachelors.", "image_url": "https://placehold.co/600x400/png?text=Cozy+Flat"},
        {"title": "Luxury Villa in Sarjapur", "city": "Bangalore", "listing_type": "Rent", "property_type": "House", "price": 80000, "description": "High-end villa with pool access.", "image_url": "https://placehold.co/600x400/png?text=Villa+with+Pool"},
        {"title": "2 BHK Apartment in HSR Layout", "city": "Bangalore", "listing_type": "Rent", "property_type": "Flat", "price": 28000, "description": "Modern apartment with amenities.", "image_url": "https://placehold.co/600x400/png?text=Apartment"},

        # Bangalore - Buy
        {"title": "3 BHK Flat in Electronic City", "city": "Bangalore", "listing_type": "Buy", "property_type": "Flat", "price": 6500000, "description": "Brand new flat in gated community.", "image_url": "https://placehold.co/600x400/png?text=Gated+Community+Flat"},
        {"title": "4 BHK Villa in Hennur", "city": "Bangalore", "listing_type": "Buy", "property_type": "House", "price": 15000000, "description": "Luxury villa with private garden.", "image_url": "https://placehold.co/600x400/png?text=Luxury+Villa"},
        {"title": "2 BHK Flat in Jayanagar", "city": "Bangalore", "listing_type": "Buy", "property_type": "Flat", "price": 8500000, "description": "Prime location with easy access.", "image_url": "https://placehold.co/600x400/png?text=Prime+Flat"},
        {"title": "Independent House in Banashankari", "city": "Bangalore", "listing_type": "Buy", "property_type": "House", "price": 12000000, "description": "Spacious independent house.", "image_url": "https://placehold.co/600x400/png?text=Independent+House"},
        {"title": "Studio Apartment in Bellandur", "city": "Bangalore", "listing_type": "Buy", "property_type": "Flat", "price": 4500000, "description": "Investment opportunity near tech parks.", "image_url": "https://placehold.co/600x400/png?text=Studio+Apartment"},

        # Mumbai - Rent
        {"title": "1 BHK Flat in Andheri West", "city": "Mumbai", "listing_type": "Rent", "property_type": "Flat", "price": 40000, "description": "Compact flat near infinity mall.", "image_url": "https://placehold.co/600x400/png?text=Compact+Flat"},
        {"title": "2 BHK House in Bandra", "city": "Mumbai", "listing_type": "Rent", "property_type": "House", "price": 120000, "description": "Sea facing independent floor.", "image_url": "https://placehold.co/600x400/png?text=Sea+Facing+House"},
        {"title": "1 RK Studio in Powai", "city": "Mumbai", "listing_type": "Rent", "property_type": "Flat", "price": 30000, "description": "Furnished studio in Hiranandani.", "image_url": "https://placehold.co/600x400/png?text=Furnished+Studio"},
        {"title": "3 BHK Apartment in Juhu", "city": "Mumbai", "listing_type": "Rent", "property_type": "Flat", "price": 150000, "description": "Luxury apartment with sea view.", "image_url": "https://placehold.co/600x400/png?text=Luxury+Apartment"},
        {"title": "2 BHK Flat in Goregaon", "city": "Mumbai", "listing_type": "Rent", "property_type": "Flat", "price": 45000, "description": "Near film city.", "image_url": "https://placehold.co/600x400/png?text=Flat+near+Film+City"},

        # Mumbai - Buy
        {"title": "2 BHK Flat in Worli", "city": "Mumbai", "listing_type": "Buy", "property_type": "Flat", "price": 25000000, "description": "Premium tower with sea link view.", "image_url": "https://placehold.co/600x400/png?text=Premium+Tower+Flat"},
        {"title": "1 BHK Flat in Borivali", "city": "Mumbai", "listing_type": "Buy", "property_type": "Flat", "price": 12000000, "description": "Close to national park.", "image_url": "https://placehold.co/600x400/png?text=Flat+near+Park"},
        {"title": "3 BHK Penthouse in Lower Parel", "city": "Mumbai", "listing_type": "Buy", "property_type": "Flat", "price": 55000000, "description": "Sky villa with private terrace.", "image_url": "https://placehold.co/600x400/png?text=Penthouse"},
        {"title": "Old House in Dadar", "city": "Mumbai", "listing_type": "Buy", "property_type": "House", "price": 35000000, "description": "Independent house in prime locality.", "image_url": "https://placehold.co/600x400/png?text=Old+House"},
        {"title": "2 BHK Flat in Chembur", "city": "Mumbai", "listing_type": "Buy", "property_type": "Flat", "price": 18000000, "description": "Well connected to BKC.", "image_url": "https://placehold.co/600x400/png?text=Flat+near+BKC"}
    ]

    for prop_data in properties:
        db_prop = models.Property(**prop_data)
        db.add(db_prop)
    
    db.commit()
    print("Database initialized with 20 properties.")
    db.close()

if __name__ == "__main__":
    init_db()
