# 🚀 Smart Process Scheduling System - Quick Start Guide

Your complete project is ready to upload to GitHub and deploy live!

## Files Ready for GitHub

All files are in: `c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website`

**Complete file list:**
```
✅ backend/app.py              - Flask API server
✅ backend/db.py               - Database module
✅ backend/scheduler.py        - Scheduling algorithms
✅ backend/ml_model.py         - ML prediction module
✅ backend/model.pkl           - Trained model
✅ frontend/index.html         - Modern UI with Gantt
✅ frontend/app.js             - JavaScript frontend
✅ scripts/train_model.py      - ML training script
✅ scripts/test_api.py         - API tests
✅ data/processes.csv          - Sample data
✅ requirements.txt            - Python dependencies
✅ Procfile                    - Heroku/Render deployment config
✅ README.md                   - Full documentation
✅ DEPLOYMENT.md               - Deployment guide
✅ .gitignore                  - Git ignore rules
```

## Step 1: Upload to GitHub (5 minutes)

### In PowerShell:
```powershell
cd c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website
git branch -M main
git remote add origin https://github.com/jeanvil16/smart-process-scheduling.git
git push -u origin main
```

Your repo will be live at:
🔗 **https://github.com/jeanvil16/smart-process-scheduling**

## Step 2: Deploy Live - Choose ONE Option

### ⭐ EASIEST: Render (Recommended)
1. Go to https://render.com (free account)
2. Click "New Web Service"
3. Connect your GitHub repo
4. Fill in:
   - Build command: `pip install -r requirements.txt`
   - Start command: `cd backend && gunicorn -w 4 -b 0.0.0.0:$PORT app:app`
5. Deploy!
6. Live URL: `https://smart-process-scheduling-xxxx.onrender.com` (in ~2 minutes)

### 🆓 Alternative: Heroku
1. Go to https://www.heroku.com (free tier with account)
2. Create app → Connect GitHub
3. Enable auto-deploy from main branch
4. Live in minutes!

### 📖 See DEPLOYMENT.md for more options

## Current Status

✅ Project created and tested locally
✅ Modern UI with Gantt visualization
✅ All 3 scheduling algorithms (FCFS, SJF, RR)
✅ SQLite database with CRUD operations
✅ ML model trained and ready
✅ CSV export feature
✅ Git initialized with 3 commits
✅ Procfile ready for cloud deployment

## What the Website Does

1. **Add Processes** - Input process name, arrival time, burst time
2. **Schedule** - Choose algorithm (FCFS/SJF/Round Robin) and run
3. **Visualize** - See Gantt chart with colored timeline
4. **Export** - Download schedule as CSV
5. **Manage** - Delete processes, clear all, run multiple times

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Backend | Flask (Python) |
| Database | SQLite |
| ML | scikit-learn Random Forest |
| Frontend | HTML5, CSS3, JavaScript |
| Deployment | Gunicorn + Render/Heroku |

## Next Actions

1. ✅ Run this in PowerShell to push to GitHub:
   ```powershell
   cd c:/Users/jeazv/OneDrive/Desktop/sem4/sps_website
   git branch -M main
   git remote add origin https://github.com/jeanvil16/smart-process-scheduling.git
   git push -u origin main
   ```

2. ✅ Go to Render.com and deploy (see DEPLOYMENT.md for detailed steps)

3. ✅ Share your live link! 🚀

## Website Currently Running Locally

📌 **Local URL**: http://127.0.0.1:5000/
- Add processes
- Run scheduler
- View Gantt chart
- Export as CSV

## Support Files

- **DEPLOYMENT.md** - Complete deployment guide with 4 options
- **README.md** - Full documentation
- **requirements.txt** - All Python packages needed

---

**Everything is ready!** Push to GitHub and deploy in minutes! 🎉
