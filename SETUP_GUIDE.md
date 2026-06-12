# 🚀 Setup Guide for Another Device

## What to Include in Your ZIP File

Before sharing, make sure your ZIP contains:

```
forest-change-detection/
├── app.py                    ✅ INCLUDE
├── detector.py              ✅ INCLUDE
├── requirements.txt         ✅ INCLUDE (IMPORTANT!)
├── README.md               ✅ INCLUDE
├── PROJECT_HIGHLIGHTS.md   ✅ INCLUDE
├── data/
│   ├── before.png         ✅ INCLUDE (sample images)
│   └── after.png          ✅ INCLUDE
├── templates/
│   ├── base.html          ✅ INCLUDE
│   ├── index.html         ✅ INCLUDE
│   ├── result.html        ✅ INCLUDE
│   ├── single_result.html ✅ INCLUDE
│   ├── 404.html           ✅ INCLUDE
│   └── 500.html           ✅ INCLUDE
└── static/
    └── uploads/           ✅ INCLUDE (empty folder)
```

### ❌ DO NOT Include:

- `__pycache__/` folders
- `.git/` folder (unless you want git history)
- `*.pyc` files
- `venv/` or `env/` virtual environment folders
- `.pytest_cache/`
- `.vscode/` settings

---

## 📋 Step-by-Step Setup on Another Device

### **Step 1: Extract ZIP File**

```bash
# Windows: Right-click → Extract All
# Mac/Linux: unzip forest-change-detection.zip
cd forest-change-detection
```

### **Step 2: Check Python Installation**

```bash
python --version
# Should show Python 3.8 or higher
```

**If Python not installed**: Download from https://www.python.org/downloads/

- ✅ Check "Add Python to PATH" during installation

### **Step 3: Create Virtual Environment** (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### **Step 4: Install Dependencies**

```bash
# This ONLY works because you included requirements.txt!
pip install -r requirements.txt
```

**What gets installed:**

- Flask (web framework)
- opencv-python (image processing)
- numpy (numerical computing)
- matplotlib (visualization)
- Pillow (image handling)
- Werkzeug (utilities)

### **Step 5: Run the Application**

```bash
python app.py
```

**You should see:**

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### **Step 6: Open in Browser**

Navigate to: `http://127.0.0.1:5000`

✅ **Done!** The app is running!

---

## 🔧 System Requirements for Other Device

| Component      | Requirement                                        |
| -------------- | -------------------------------------------------- |
| **OS**         | Windows, Mac, or Linux                             |
| **Python**     | 3.8 or higher                                      |
| **RAM**        | 2GB minimum (4GB recommended)                      |
| **Disk Space** | 500MB free                                         |
| **Browser**    | Any modern browser (Chrome, Firefox, Edge, Safari) |

---

## ⚙️ Troubleshooting on New Device

### Problem: "Python not found"

**Solution**: Install Python from https://www.python.org/ (check "Add to PATH")

### Problem: "pip not found"

**Solution**: Python wasn't added to PATH. Reinstall Python with "Add to PATH" checked

### Problem: "ModuleNotFoundError: No module named 'flask'"

**Solution**: Make sure you:

1. Created virtual environment
2. Activated it
3. Ran `pip install -r requirements.txt`

### Problem: "Port 5000 already in use"

**Solution**: Edit `app.py` last line from:

```python
app.run(debug=True, host="127.0.0.1", port=5000)
```

to:

```python
app.run(debug=True, host="127.0.0.1", port=5001)  # Use 5001 or any free port
```

Then access at: `http://127.0.0.1:5001`

### Problem: File upload doesn't work

**Solution**: Create `static/uploads/` folder if missing

```bash
mkdir static/uploads
```

### Problem: Images not found

**Solution**: Make sure `data/before.png` and `data/after.png` exist in the project root

---

## 💡 Pro Tips for Sharing

### Option 1: ZIP File (Simplest)

```bash
# Windows PowerShell
Compress-Archive -Path forest-change-detection -DestinationPath forest-change-detection.zip

# Mac/Linux
zip -r forest-change-detection.zip forest-change-detection/
```

### Option 2: GitHub (Most Professional)

1. Create repo on GitHub
2. Push code: `git push origin main`
3. Share repo link
4. Others can clone: `git clone [link]`

### Option 3: Email (Quick Share)

- ZIP file works perfectly
- Keep ZIP size under 100MB
- Exclude unnecessary folders

---

## 📱 Running on Different Devices Simultaneously

**Can multiple people use it at the same time?**

Yes! For LOCAL network:

```python
# In app.py, change:
app.run(debug=True, host="127.0.0.1", port=5000)

# To:
app.run(debug=True, host="0.0.0.0", port=5000)
```

Then other devices can access at: `http://[YOUR_IP]:5000`

Find your IP:

- Windows: `ipconfig` → Look for IPv4 Address
- Mac/Linux: `ifconfig` → Look for inet

---

## 🔒 Before Sharing - Security Checklist

- ✅ Turn off debug mode for production:

  ```python
  app.run(debug=False)  # Don't expose debug info
  ```

- ✅ Remove any sensitive data
- ✅ Verify all required files are included
- ✅ Test on another computer first
- ✅ Include this setup guide

---

## 📦 Alternative: Use Docker (Advanced)

For even easier sharing across devices, create a `Dockerfile`:

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Then anyone can run:

```bash
docker build -t forest-ai .
docker run -p 5000:5000 forest-ai
```

---

## ✅ Quick Checklist Before Sharing

- [ ] ZIP file includes all required files
- [ ] ZIP file excludes `__pycache__`, `venv`, `.git`
- [ ] `requirements.txt` is included and up-to-date
- [ ] `static/uploads/` folder exists
- [ ] `data/before.png` and `data/after.png` exist
- [ ] All templates in `templates/` folder
- [ ] README.md has clear instructions
- [ ] Tested on another device (if possible)
- [ ] Created `SETUP_GUIDE.md` for recipients

---

## 🎯 Summary for Your Friend/Teacher

Just need them to:

1. Extract ZIP
2. Run: `pip install -r requirements.txt`
3. Run: `python app.py`
4. Open: `http://127.0.0.1:5000`

That's it! 🚀

---

**Need help creating the ZIP? Let me know!**
