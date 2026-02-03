# GitHub Upload Instructions

Your Smart Process Scheduling System (SPS) project is now ready for GitHub.

## Steps to Upload to GitHub

### 1. Create a GitHub Repository
- Go to https://github.com/new
- Name: `smart-process-scheduling` (or your preferred name)
- Description: "Smart Process Scheduling System with OS algorithms, Database management, and ML techniques"
- Choose **Public** or **Private**
- Do NOT initialize with README (you already have one)
- Click "Create repository"

### 2. Push Your Local Repo to GitHub
After creating the GitHub repo, you'll see push commands. In PowerShell, run:

```powershell
cd c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/smart-process-scheduling.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

### 3. (Optional) Set Up Personal Access Token
If you get authentication errors:
- Go to GitHub Settings → Developer Settings → Personal Access Tokens → Tokens (classic)
- Create a new token with `repo` scope
- Use the token as your password when prompted

## Project Structure

The repo contains:
- `backend/`: Flask API (processes, scheduling, ML prediction)
- `frontend/`: HTML/JS UI with Gantt visualization
- `scripts/`: ML training script
- `data/`: Sample training data and SQLite DB
- `requirements.txt`: Python dependencies
- `README.md`: Full documentation

## Running Locally

```powershell
cd sps_website
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd backend
python app.py
```

Then open http://127.0.0.1:5000/ in your browser.

## Features

✅ Database Management (SQLite with CRUD operations)
✅ OS Scheduling Algorithms (FCFS, SJF, Round Robin)
✅ Machine Learning (Priority prediction model)
✅ Web Interface (Modern Gantt chart visualization)
✅ CSV Export (Download schedules)
✅ Process Management (Add, delete, list processes)

Good luck with your project!
