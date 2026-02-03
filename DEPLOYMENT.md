# Smart Process Scheduling System - Deployment Guide

## Project Overview

A modern web application for process scheduling that combines:
- **Database Management**: SQLite for persistent data storage
- **OS Scheduling Algorithms**: FCFS, SJF, Round Robin
- **Machine Learning**: Priority prediction using Random Forest classifier
- **Beautiful UI**: Modern Gantt chart visualization with export

## Files to Upload on GitHub

Your complete project is ready at: `c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website`

### Project Structure
```
sps_website/
├── backend/
│   ├── app.py                 # Flask API server
│   ├── db.py                  # SQLite database module
│   ├── scheduler.py           # Scheduling algorithms (FCFS, SJF, RR)
│   ├── ml_model.py            # ML priority prediction
│   └── model.pkl              # Trained Random Forest model
├── frontend/
│   ├── index.html             # Modern UI (gradient, cards, Gantt)
│   └── app.js                 # JavaScript frontend logic
├── scripts/
│   ├── train_model.py         # ML model training script
│   └── test_api.py            # API testing script
├── data/
│   ├── processes.csv          # Sample training data
│   └── processes.db           # SQLite database (generated)
├── requirements.txt           # Python dependencies
├── README.md                  # Documentation
└── .gitignore                 # Git ignore rules
```

## GitHub Upload Steps

### Step 1: Create GitHub Repository
1. Go to https://github.com/new
2. Fill in:
   - **Repository name**: `smart-process-scheduling`
   - **Description**: Smart Process Scheduling System with OS algorithms, Database management, and ML
   - **Public**: Selected (for easy sharing)
3. **Do NOT** initialize with README, .gitignore, or license
4. Click "Create repository"

### Step 2: Push to GitHub
In PowerShell, run:

```powershell
cd c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website
git branch -M main
git remote add origin https://github.com/jeanvil16/smart-process-scheduling.git
git push -u origin main
```

Your GitHub repo: `https://github.com/jeanvil16/smart-process-scheduling`

### Step 3: (If Authentication Error)
If Git asks for authentication:
1. Go to GitHub Settings → Developer Settings → Personal Access Tokens → Tokens (classic)
2. Click "Generate new token"
3. Select `repo` scope
4. Copy the token and use it as your password

## Making the Website Live - Deployment Options

### Option 1: Render (Recommended - Free)
Deploy for free with auto-deploys from GitHub.

**Steps:**
1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect your GitHub repo
5. Fill in:
   - **Name**: `smart-process-scheduling`
   - **Runtime**: `Python 3`
   - **Build command**: `pip install -r requirements.txt`
   - **Start command**: `cd backend && python app.py`
6. Click "Create Web Service"
7. Wait ~2 minutes for deployment
8. Your live URL: `https://smart-process-scheduling-xxxxx.onrender.com`

### Option 2: Heroku (Free with Account)
1. Sign up at https://www.heroku.com
2. Create `Procfile` in project root:
   ```
   web: cd backend && gunicorn -w 4 -b 0.0.0.0:$PORT app:app
   ```
3. Install gunicorn: `pip install gunicorn`
4. Commit and push to GitHub
5. In Heroku dashboard, connect GitHub repo
6. Enable auto-deploy from main branch

### Option 3: PythonAnywhere (Beginner-Friendly)
1. Go to https://www.pythonanywhere.com
2. Sign up for free account
3. Upload files via web interface
4. Configure WSGI file to point to `backend/app.py`
5. Reload web app

### Option 4: AWS (Most Control)
1. Use Elastic Beanstalk with Flask
2. Deploy via EB CLI
3. More complex but most scalable

## Running Locally (for testing before deployment)

```powershell
# Navigate to project
cd c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run Flask backend
cd backend
python app.py
```

Then open: **http://127.0.0.1:5000/**

## Features Included

✅ **Database Management** - SQLite CRUD operations (add, list, delete processes)
✅ **OS Scheduling** - FCFS, Shortest Job First, Round Robin algorithms
✅ **Machine Learning** - Random Forest model for priority prediction
✅ **Modern Web UI** - Gradient background, card layout, Gantt chart visualization
✅ **CSV Export** - Download schedules as CSV files
✅ **Responsive Design** - Works on desktop, tablet, mobile
✅ **Hover Effects** - Interactive timeline with smooth animations
✅ **Real-time Updates** - Add/delete processes and see schedule change instantly

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/processes` | Get all processes |
| POST | `/api/processes` | Add new process |
| DELETE | `/api/processes/<id>` | Delete process by ID |
| POST | `/api/schedule` | Generate schedule |
| POST | `/api/schedule/export` | Export schedule as CSV |
| POST | `/api/predict` | Predict process priority |
| POST | `/api/clear` | Clear all processes |

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite3
- **ML**: scikit-learn (Random Forest)
- **Frontend**: HTML5, CSS3, JavaScript
- **Scheduling**: Custom algorithms (FCFS, SJF, Round Robin)

## Troubleshooting

**Port already in use:**
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Dependencies not installing:**
```powershell
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

**Git push fails:**
```powershell
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

## Next Steps

1. ✅ Push to GitHub
2. Deploy using Render (easiest, free)
3. Share live URL: `https://smart-process-scheduling-xxxxx.onrender.com`
4. Extend features (authentication, user sessions, advanced ML)

## Support

For questions about deployment:
- Render docs: https://docs.render.com
- Flask docs: https://flask.palletsprojects.com
- scikit-learn docs: https://scikit-learn.org

Good luck with your project! 🚀
