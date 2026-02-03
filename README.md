# Smart Process Scheduling System (SPS) Website

This is a small prototype web application demonstrating:
- Database management (SQLite) for storing process data
- Operating System scheduling algorithms (FCFS, SJF, Round Robin)
- A simple Machine Learning component to predict process priority

Structure
- backend/: Flask API and modules (DB, scheduler, ML helper)
- frontend/: Simple HTML/JS interface
- scripts/: Training script for the ML model
- data/: sample CSV and DB file

Quick start (Windows, PowerShell)
1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the backend (from the `backend` folder):

```powershell
cd backend
python app.py
```

4. Open `frontend/index.html` in your browser (or serve it with a static server). The frontend calls the API at `http://localhost:5000`.

Notes
- `scripts/train_model.py` shows how to train a basic classifier and save `backend/model.pkl`.
- This is a scaffold: extend the ML features, add authentication, or persist more fields as needed.
 
Exporting the schedule

- The frontend has an `Export CSV` button next to `Run Scheduler` which downloads the currently computed schedule as `schedule.csv`.
- You can also POST to the backend endpoint to obtain a CSV directly:

```powershell
curl -X POST http://127.0.0.1:5000/api/schedule/export -H "Content-Type: application/json" -d "{\"algorithm\":\"fcfs\", \"quantum\":2}"
```

The CSV contains `name,start,end,duration` columns.
