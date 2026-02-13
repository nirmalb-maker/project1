# MagicBricks Clone - Project 1

This project is a property search website built with React and FastAPI.

## Setup Instructions

### Backend
1. Open a terminal in the `backend` folder.
2. Install dependencies:
   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic
   ```
3. Run the database initialization:
   ```bash
   python init_db.py
   ```
4. Start the server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

### Frontend
1. Open a terminal in the `frontend` folder.
2. Install dependencies (Node Modules were excluded from the export):
   ```bash
   npm install
   ```
3. Start the application:
   ```bash
   npm run dev
   ```

For more details, check `walkthrough.md`.
