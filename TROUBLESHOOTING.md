# ❌ START.bat Issues? Read This!

## The Problem You're Facing

Your Windows has **PowerShell execution policy disabled**, which prevents scripts from running. Your original START.bat tried to use PowerShell to activate the virtual environment.

**Error Message:**
```
Activate.ps1 cannot be loaded because running scripts is disabled on this system
```

---

## ✅ SOLUTION - Choose One (Easiest First)

### **OPTION 1: Use the Simple Launcher (RECOMMENDED ⭐)**

Just double-click:
```
RUN_SIMPLE.bat
```

This bypasses all PowerShell issues and runs everything directly. Takes 1-2 minutes to install and then starts the server.

---

### **OPTION 2: Use Updated START.bat**

We've updated **START.bat** to work without PowerShell activation.

Just double-click as before:
```
START.bat
```

It now uses `venv\Scripts\python.exe` directly instead of activating.

---

### **OPTION 3: Enable PowerShell Scripts (Advanced)**

If you want to fix the root issue:

**Step 1:** Double-click:
```
ENABLE_SCRIPTS.bat
```

This fixes the PowerShell execution policy for current user.

**Step 2:** Then use original START.bat normally.

---

### **OPTION 4: Manual Setup (Most Control)**

Open Command Prompt (not PowerShell) and run:

```bash
# Navigate to project folder
cd /d "C:\Users\aadii\OneDrive\Desktop\ASTITWA"

# Install dependencies globally
python -m pip install fastapi uvicorn motor pymongo pydantic python-multipart

# Start server
python app.py
```

Then open: `http://localhost:8000`

---

## 📋 Step-by-Step Instructions

### If using RUN_SIMPLE.bat:
1. Double-click `RUN_SIMPLE.bat`
2. Wait for "Dependencies ready" message
3. See "🚀 Server starting..."
4. Open browser to http://localhost:8000
5. Press CTRL+C to stop

### If manually installing:
```
# Command Prompt (CMD)
cd /d "C:\Users\aadii\OneDrive\Desktop\ASTITWA"
python -m pip install fastapi uvicorn motor pymongo pydantic python-multipart
python app.py
```

---

## 🔧 What's Different Now?

| Issue | Old START.bat | New START.bat | RUN_SIMPLE.bat |
|-------|---|---|---|
| PowerShell issue | ❌ Fails | ✅ Fixed | ✅ N/A |
| Virtual env | Uses activation | Direct path | Skips |
| Fallback option | ❌ No | ✅ Yes | ✅ Yes |
| Install time | Varies | 1-2 min | 1-2 min |
| Works always | ❌ No | ✅ High | ✅ High |

---

## 🆘 Still Not Working?

### Check 1: Python installed?
```
python --version
```
Should show `Python 3.8+`

If not, download from: https://www.python.org/downloads/

### Check 2: Port 8000 in use?
```
netstat -ano | findstr :8000
```

If shows something, try: `python app.py --port 8001`

### Check 3: Missing dependencies?
```
python -m pip list
```

Should show: fastapi, uvicorn, motor, pymongo, pydantic

If not, run:
```
python -m pip install fastapi uvicorn motor pymongo pydantic python-multipart
```

### Check 4: App code issue?
```
python -m py_compile app.py
```

If no error, app syntax is fine.

---

## 🎯 Quick Summary

**You're missing:** Python dependencies installation

**Why it happened:** PowerShell execution policy

**How to fix:** Just use `RUN_SIMPLE.bat` - it handles everything!

---

## 📌 Which File to Use?

| Scenario | Use This |
|----------|----------|
| First time, want easiest | **RUN_SIMPLE.bat** ⭐ |
| Want virtual environment | **START.bat** (updated) |
| Want to fix system policy | **ENABLE_SCRIPTS.bat** |
| Know what doing, manual | Command Prompt manual |

---

## ✨ Next Steps

1. Delete the `venv` folder (if exists) - it'll be recreated
2. Double-click: `RUN_SIMPLE.bat`
3. Wait for install to complete
4. Open: `http://localhost:8000`
5. Done! 🎉

---

**Questions?**
- All files in: `C:\Users\aadii\OneDrive\Desktop\ASTITWA\`
- App should run at: `http://localhost:8000`
- To stop: Press `CTRL+C` in the window
