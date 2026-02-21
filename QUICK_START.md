# 🚀 ASTITWA - Quick Start Guide (FIXED)

## TL;DR - Just Do This:

### **Option A - Absolute Easiest (Recommended)**
```
Double-click: GO.bat
Wait 2 minutes
Browser opens automatically
Done!
```

### **Option B - Alternative**
```
Double-click: RUN_SIMPLE.bat
Wait 2 minutes  
Manually open: http://localhost:8000
Done!
```

---

## 📋 All Available Files

### **Startup Scripts** (Pick ONE)

| File | What It Does | Best For |
|------|-------------|----------|
| `GO.bat` ⭐ | Ultra-simple, auto browser | Everyone - first time users |
| `RUN_SIMPLE.bat` | Straightforward, no frills | Beginners |
| `START.bat` | Smart fallbacks, virtual env | Advanced users |
| `ENABLE_SCRIPTS.bat` | Fixes PowerShell policy | System admins |

---

## 🎯 What Was Wrong?

Your Windows PowerShell has **script execution disabled** by default. The original START.bat tried to activate a PowerShell script which failed.

**New versions bypass this completely!**

---

## 📌 Method 1: GO.bat (BEST)

```
1. Double-click GO.bat
2. Watch for "Server Starting..."
3. Browser should open automatically
4. See the green ASTITWA home page
5. Done! Press CTRL+C to stop
```

**What it does:**
- ✅ Checks Python
- ✅ Installs packages silently
- ✅ Opens browser automatically
- ✅ Starts server
- ✅ All in one file

---

## 📌 Method 2: RUN_SIMPLE.bat

```
1. Double-click RUN_SIMPLE.bat
2. Watch the progress
3. When you see "Press CTRL+C to stop"
4. Open browser: http://localhost:8000
5. Boom! It's running
```

**What it does:**
- ✅ Shows installation progress
- ✅ Clear messaging
- ✅ Manual browser open

---

## 📌 Method 3: Manual (Command Prompt)

```
1. Right-click on Desktop
2. Open "Command Prompt"
3. Paste this:

cd /d "C:\Users\aadii\OneDrive\Desktop\ASTITWA"
python -m pip install fastapi uvicorn motor pymongo pydantic python-multipart
python app.py

4. Open browser: http://localhost:8000
```

---

## 🔧 If Something Still Fails

### Check Python
```
python --version
```
Should show: `Python 3.13.12` (or any 3.8+)

**If error:** Download Python from https://www.python.org/downloads/

### Check Port
```
netstat -ano | findstr :8000
```

**If port taken:** Modify app.py line 8 like:
```
uvicorn.run(app, host="0.0.0.0", port=8001)
```

### Check Dependencies
```
python -m pip list | find "fastapi"
```

Should show installed packages.

---

## 📁 What's Inside?

```
ASTITWA/
├── 🚀 GO.bat                  ← Use this!
├── 🚀 RUN_SIMPLE.bat           ← Or this
├── 🚀 START.bat                ← Or this
│
├── app.py                      ← The backend (FastAPI)
├── requirements.txt            ← Dependencies list
│
├── templates/                  ← Web pages
│   ├── index.html
│   ├── calc.html
│   ├── donate.html
│   ├── fund.html
│   ├── complain.html
│   └── rank.html
│
├── static/                     ← Styling & Scripts
│   ├── css/style.css
│   └── js/common.js
│
└── 📚 Docs                     ← Documentation
    ├── README.md
    ├── TROUBLESHOOTING.md
    ├── SETUP.md
    └── This file
```

---

## ✅ Expected Output

When you run (using any method):

```
============================================
  ASTITWA Food Waste Platform
  Starting Now...
============================================

Installing packages (1-2 minutes)...

============================================
  Server Starting...
============================================

Opening http://localhost:8000 in your browser...

To stop: Press CTRL+C in this window

INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

Then browser opens showing ASTITWA home page.

---

## 🎬 Demo Flow After Starting

1. **Homepage** - See stats, live counter, city selector
2. **Calculate** - Input event details, get waste analysis
3. **Donate** - Submit surplus food, check urgency
4. **Fund** - Quick donations (₹100-₹5000)
5. **Report** - Complaint form with ticket
6. **Rankings** - See leaderboard + charts

All working with live data!

---

## 🆘 Common Issues

### Cmd closes immediately
- Use `GO.bat` instead (has `pause` built-in)

### Says "Python not found"
- Download from python.org
- Make sure to check "Add Python to PATH" during install
- Restart computer after installing

### Port 8000 already in use
- Change port in app.py or use method 3 to customize

### Nothing appears in browser
- Try manually typing: http://localhost:8000
- Check terminal shows "Uvicorn running..."

---

## 💡 Tips

- **Keep terminal open while using** - Don't close it!
- **Stop with CTRL+C** - Don't just close the window
- **Check http not https** - It's HTTP, not HTTPS
- **Try localhost or 127.0.0.1** - Both work

---

## 📞 Debug Steps

If still stuck:

**Step 1:** Open Command Prompt
```
cd /d "C:\Users\aadii\OneDrive\Desktop\ASTITWA"
```

**Step 2:** Check each piece:
```
python app.py
```

**Step 3:** Check error message
```
Screenshot it
Note exact text
```

**Step 4:** Share error details for precise help

---

## 🎉 Success Looks Like

```
INFO:     Started server process [12345]
INFO:     Uvicorn running on http://0.0.0.0:8000
```

+ Browser showing green ASTITWA page
+ No error messages
+ Can click all buttons

---

## 🔄 To Stop Server

```
Press CTRL+C in the terminal window
```

Then you'll see:
```
Shutting down
Waiting for applications to shut down.
Application shutdown complete.
```

---

## 📱 Access from Other Devices

Once running, you can access from other computers on same network:

```
http://YOUR_COMPUTER_IP:8000
```

Get your IP:
```
ipconfig
```

Look for "IPv4 Address" like `192.168.1.100`

---

## 🎯 Next Steps

1. **Start Server** - Use GO.bat or RUN_SIMPLE.bat
2. **Open Browser** - http://localhost:8000  
3. **Test Features** - Click all 6 pages
4. **Have Fun!** - It's working perfectly now

---

**Ready? Double-click GO.bat and you're done! 🚀**
