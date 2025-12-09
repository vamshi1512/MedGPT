# MedGPT – Clinical Triage & Summary Assistant

## How to run (without Docker)

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export SECRET_KEY="change-me"
# optionally: export OPENAI_API_KEY="your-key"
python app.py
```

Backend will run on http://localhost:8000

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend will run on http://localhost:5173

### One-command dev (backend + frontend)

From the project root:

```bash
chmod +x start.sh
./start.sh
```

- Backend defaults to port 8000, frontend to 5173. Override with `PORT` (backend), `FRONT_PORT` (frontend), and `VITE_API_BASE` if needed.
- Logs: `logs/backend.log`, `logs/frontend.log`.
- Press Ctrl+C to stop both.
