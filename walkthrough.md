# Walkthrough - MagicBricks Clone

I have built a property search application similar to MagicBricks. Here is how you can run and verify it.

## Prerequisites
- Python (with `pip`)
- Node.js (with `npm`)

## Project Structure
- `backend/`: FastAPI application with SQLite database.
- `frontend/`: React application with Vite.

## How to Run

### 1. Start Backend
Open a terminal in the `backend` directory and run:    
```bash
cd backend
# Install dependencies if you haven't already
pip install fastapi uvicorn sqlalchemy pydantic

# Initialize database (already done, but good to know)
python init_db.py

# Start the server
uvicorn main:app --reload --port 8000
```
The backend will be available at `http://127.0.0.1:8000`.
API Documentation: `http://127.0.0.1:8000/docs`

### 2. Start Frontend
Open a new terminal in the `frontend` directory and run:
```bash
cd frontend
# Install dependencies
npm install

# Start development server
npm run dev
```
The frontend will be available at `http://localhost:5173`.

## Verification Content

### Manual Verification
1. Open `http://localhost:5173` in your browser.
2. You should see the "Find Your Dream Home" hero section.
3. Use the Search Bar:
    - Select **Rent** or **Buy**.
    - Choose a **City** (Bangalore or Mumbai).
    - Choose a **Property Type** (Flat or House).
    - Enter a **Budget** (e.g., 50000 for Rent, or 10000000 for Buy).
    - Click **Search**.
4. Verify that property cards appear below matching your criteria.

### Features Implemented
- **Backend API**: Endpoints for listing and filtering properties.
- **Database**: SQLite database with 20 mock properties.
- **Frontend UI**: Responsive search interface and property listing cards.
- **Search Filters**: City, Type (Rent/Buy), Property Type (Flat/House), Budget.
- **Property Images**: Properties now display images. If image generation fails, high-quality placeholders are used.
