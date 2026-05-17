# Ahmed Abdulhamid Platform

Bilingual Arabic/English AI Education & Digital Transformation platform.

## Structure
- `frontend/` React + Vite + Tailwind
- `backend/` Python FastAPI starter API

## Run frontend locally
```bash
cd frontend
npm install
npm run dev
```

## Run backend locally
```bash
cd backend
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Deploy
Recommended:
- Frontend: Vercel or Railway
- Backend: Railway or Render
- Database later: PostgreSQL
