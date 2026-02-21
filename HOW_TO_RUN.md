# 🚀 HOW TO RUN ASTITWA - Complete Guide

## TL;DR (30 seconds)

```powershell
cd 'C:\Users\aadii\OneDrive\Desktop\ASTITWA'
.\GO.bat
```

Then visit: **http://127.0.0.1:8000**

Done. ✅

---

## Full Install & Run Guide

### Prerequisites

You **must have** one of the following:

- **Python 3.8+** installed and in PATH
  - Check: Open PowerShell, type `python --version`
  - If not installed: Download from https://www.python.org/downloads/
  - **IMPORTANT:** Check "Add Python to PATH" during installation

OR

- **venv directory present** in this folder (already created)
  - Check: Look for `venv` folder here

### Method 1: Automatic (Recommended)

**Step 1: Open File Explorer**
- Navigate to: `C:\Users\aadii\OneDrive\Desktop\ASTITWA`

**Step 2: Double-click `GO.bat`**
- A command window appears
- Messages scroll: "Installing packages…" (1–2 minutes first time)
- Browser opens automatically to http://127.0.0.1:8000
- **Leave the command window open** (it's the server)

**Step 3: Done!**
- Explore all 6 pages
- Fill forms and see responses
- To stop: Close the command window or press `Ctrl+C`

**Screenshots of expected output:**
```
============================================
  ASTITWA Food Waste Platform
  Starting Now...
============================================

Using Python: C:\Users\aadii\OneDrive\Desktop\ASTITWA\venv\Scripts\python.exe
Installing required packages (may take 1-2 minutes)...
[Collecting fastapi, uvicorn, ...]
Installing collected packages: fastapi, uvicorn, ...
Successfully installed ...

============================================
  Server Starting...
============================================

Opening http://127.0.0.1:8000 in your browser...
To stop: Press CTRL+C in this window

INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

---

### Method 2: Manual (PowerShell)

If `GO.bat` doesn't work or you prefer seeing each step:

**Step 1: Open PowerShell**
- Press `Win+X`, select "Windows PowerShell" (or "Terminal")

**Step 2: Navigate to project**
```powershell
cd 'C:\Users\aadii\OneDrive\Desktop\ASTITWA'
```

**Step 3: Check Python**
```powershell
python --version
```
- Should show: `Python 3.13.12` or similar

**Step 4: Create virtual environment (optional, one-time)**
```powershell
python -m venv venv
```
- Creates `venv` folder (20–30 seconds)

**Step 5: Activate venv (Windows PowerShell method)**
```powershell
& '.\venv\Scripts\Activate.ps1'
```
- Prompt changes to `(venv) PS ...`
- If error: Try using Command Prompt (`cmd.exe`) instead and run: `venv\Scripts\activate.bat`

**Step 6: Install packages**
```powershell
pip install -r requirements.txt
```
- Downloads and installs 6 packages (1–2 minutes)
- Look for: "Successfully installed fastapi uvicorn motor pymongo pydantic python-multipart"

**Step 7: Start server**
```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
- Output:
  ```
  INFO:     Uvicorn running on http://127.0.0.1:8000
  INFO:     Application startup complete
  ```

**Step 8: Open browser**
- Visit: http://127.0.0.1:8000

**Step 9: Stop server**
- In PowerShell: Press `Ctrl+C`

---

### Method 3: Without Virtual Environment

If you don't want to use `venv`:

```powershell
cd 'C:\Users\aadii\OneDrive\Desktop\ASTITWA'
pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

**Note:** Packages install globally. Not recommended for multiple projects, but works fine for this demo.

---

## Troubleshooting

### Issue: "GO.bat does nothing (no window opens)"

**Solution 1: Run from PowerShell**
```powershell
cd 'C:\Users\aadii\OneDrive\Desktop\ASTITWA'
.\GO.bat
```

**Solution 2: Check if server already running**
```powershell
netstat -aon | Select-String ":8000"
```
- If you see `LISTENING`, the server is already running. Just open http://127.0.0.1:8000
- To stop: Find the PID (rightmost number), then:
  ```powershell
  Stop-Process -Id <PID> -Force
  ```

### Issue: "Python not found"

**Check installation:**
```powershell
python --version
```

**If fails:**
- Download Python 3.8+ from https://www.python.org/
- Re-run installer, **CHECK "Add Python to PATH"**
- Restart PowerShell
- Try again

### Issue: "Port 8000 already in use"

**Find who's using it:**
```powershell
netstat -aon | Select-String ":8000"
```

**Kill the process:**
```powershell
Stop-Process -Id <PID> -Force
```

**Try different port:**
```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 9000
```
Then visit: http://127.0.0.1:9000

### Issue: "SSL Certificate error"

**Just use HTTP** (not HTTPS). The app runs on `http://127.0.0.1:8000` locally, which is safe.

### Issue: "Browser shows 404 Not Found"

- Make sure you're visiting `http://127.0.0.1:8000` (not `localhost` or `127.0.0.1:8000/index.html`)
- Check that `templates/index.html` exists in this folder

### Issue: Forms submit but nothing happens

- Open browser DevTools: **Ctrl+Shift+I**
- Go to **Console** tab
- Look for red errors
- Most common: React Native to `/api/...` endpoints failing
  - Check: Is the server still running? (see the PowerShell window)

### Issue: "ModuleNotFoundError: No module named 'fastapi'"

**Solution:**
```powershell
pip install -r requirements.txt
```

If still fails, try:
```powershell
pip install --upgrade pip
pip install fastapi uvicorn motor pymongo pydantic python-multipart
```

---

## Testing Without Manual Browser (Advanced)

### Test 1: GET root page

```powershell
Invoke-WebRequest -Uri http://127.0.0.1:8000 -OutFile index.html
```

### Test 2: GET stats API

```powershell
Invoke-WebRequest -Uri http://127.0.0.1:8000/api/stats -UseBasicParsing | Select-Object -ExpandProperty Content
```

### Test 3: POST waste calculation

```powershell
$body = @{people_count=10; chapati_kg=1; rice_kg=1; veg_kg=1} | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/calculate-waste -Method POST -Body $body -ContentType 'application/json'
```

**Expected response:**
```json
{
  "suggested": { "rice_kg": 1.5, "chapati_kg": 2.0, "veg_kg": 2.0 },
  "actual": { "rice_kg": 1.0, "chapati_kg": 1.0, "veg_kg": 1.0 },
  "waste": { "rice_kg": 0, "chapati_kg": 0, "veg_kg": 0, "total_kg": 0, "percentage": 0.0 },
  "risk_level": "LOW"
}
```

### Test 4: POST donation

```powershell
$body = @{
  donor_name='Test Donor'
  email='test@example.com'
  food_type='Tomato'
  quantity_kg=5
  location='Delhi'
  expiry_days=2
} | ConvertTo-Json

Invoke-RestMethod -Uri http://127.0.0.1:8000/api/donate-veg -Method POST -Body $body -ContentType 'application/json'
```

**Expected response:**
```json
{
  "success": true,
  "donation_id": 1,
  "message": "Thank you! 5.0kg of Tomato donation received.",
  "meals_impact": 20
}
```

---

## Running on Different Machines

### On Another Computer

1. Copy entire `ASTITWA` folder to the other computer
2. Install Python 3.8+ on that computer
3. Run `GO.bat` (or follow Method 2)

### On Linux / macOS

```bash
cd ~/Desktop/ASTITWA
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

Visit: http://localhost:8000

### On Docker (Production-ready)

Create `Dockerfile` in the same folder:

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

Then:
```bash
docker build -t astitwa .
docker run -p 8000:8000 astitwa
```

Visit: http://localhost:8000

---

## Understanding the Code Structure

### Main Files

| File | Purpose | How it works |
|------|---------|-------------|
| `app.py` | Backend server | Defines all API routes and logic |
| `requirements.txt` | Dependencies | Lists Python packages to install |
| `GO.bat` | Auto-launcher | Installs packages and runs server |
| `templates/index.html` | Home page | Main landing page HTML |
| `templates/calc.html` | Waste calculator | Form for waste calculation |
| `templates/donate.html` | Donation form | Food donation submission |
| `templates/fund.html` | Funding form | Monetary donation submission |
| `templates/complain.html` | Complaint form | Issue reporting |
| `templates/rank.html` | Leaderboard | Rankings and charts |
| `static/css/style.css` | Styling | All CSS for all pages |
| `static/js/common.js` | Utilities | Shared JavaScript functions |

### Data Flow

```
User opens browser
       ↓
http://127.0.0.1:8000 → FastAPI serves templates/index.html
       ↓
User clicks link to /calc.html → FastAPI serves templates/calc.html
       ↓
User fills form and clicks "Calculate"
       ↓
common.js calls POST /api/calculate-waste with form data
       ↓
app.py receives request, validates with Pydantic, calculates waste
       ↓
Returns JSON response
       ↓
common.js receives JSON, displays results on page
       ↓
User sees results live (no page reload)
```

---

## Customization

### Change Port

Edit `GO.bat` or command, replace `8000` with desired port:
```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 9000
```

### Add MongoDB (Production)

In `app.py`, uncomment lines 13–14:
```python
from motor.motor_asyncio import AsyncIOMotorClient

app = FastAPI(...)
MONGO_URI = "mongodb+srv://user:password@cluster.mongodb.net/food_waste"
client = AsyncIOMotorClient(MONGO_URI)
db = client.food_waste
```

Replace `mongodb+srv://user:password@...` with your MongoDB Atlas connection string.

### Change Styling

Edit `static/css/style.css`:
- Line 4: `--primary-green: #38a169;` → change to any hex color
- Entire file is comment-documented

### Add New Page

1. Create `templates/newpage.html`
2. Add route in `app.py`:
   ```python
   @app.get("/newpage.html")
   async def new_page():
       return FileResponse("templates/newpage.html", media_type="text/html")
   ```
3. Add link in navigation (in each template's navbar)

---

## Performance & Monitoring

### Check Server Health

```powershell
Invoke-WebRequest -Uri http://127.0.0.1:8000/api/stats -UseBasicParsing
```

### Monitor Live Requests

Keep the server terminal/PowerShell window open. You'll see logs:
```
INFO:     GET http://127.0.0.1:8000/ [200]
INFO:     POST http://127.0.0.1:8000/api/calculate-waste [200]
```

### Check Memory Usage

```powershell
Get-Process -Name python* | Select-Object Name, @{l='MB';e={$_.WS/1MB -as [int]}}
```

Typical: 50–100 MB (completely acceptable)

---

## FAQ

**Q: How long does startup take?**
- First run: 1–2 minutes (package install)
- Subsequent runs: <5 seconds

**Q: Can multiple people use it at the same time?**
- Yes. Uvicorn handles concurrent requests. With in-memory storage, no race conditions for this MVP.

**Q: Does it work offline?**
- No. Backend must be running. Browser must connect to 127.0.0.1:8000.

**Q: Can I deploy it to the internet?**
- Yes. Change `--host 127.0.0.1` to `--host 0.0.0.0` or deploy to Heroku/Railway/AWS. Requires MongoDB for persistence.

**Q: Is it safe?**
- For local hackathon: yes. For web (public): add HTTPS, authentication, rate limiting, input sanitization.

**Q: Can I add login/authentication?**
- Yes. Use libraries like `python-jose` + `passlib` for JWT tokens. Not included in MVP.

**Q: How do I reset the data?**
- Restart the server (close and re-run `GO.bat`). Data is wiped.

**Q: Can I export the data?**
- Currently: no. Would need to add `GET /api/export-csv` endpoint in `app.py`.

---

## Support

- **Errors?** Check `TROUBLESHOOTING.md`
- **Architecture questions?** See `PRESENTATION_NOTES.md`
- **Full docs?** See `README.md`
- **Need help now?** Mentor your project or look at inline code comments in `app.py`

---

## Quick Checklist Before Demo

- [ ] `GO.bat` runs without errors
- [ ] Server window shows "Application startup complete"
- [ ] Browser opens to http://127.0.0.1:8000 automatically
- [ ] All 6 nav links work (no 404 errors)
- [ ] Home page stats visible
- [ ] Waste calculator form submits successfully
- [ ] Donation form submits successfully
- [ ] All 6 pages load without console errors (Ctrl+Shift+I → Console)

---

## Next Steps (After Demo)

1. **Add MongoDB** (persistent storage)
2. **Deploy to Heroku/Railway** (public URL)
3. **Add authentication** (email login)
4. **Mobile optimization** (test on phone)
5. **Add email notifications** (send confirmation emails)

---

📧 **All set!** Go run `GO.bat` and enjoy your ASTITWA platform. 🌱
