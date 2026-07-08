# Setup and Installation Guide

## 📋 Prerequisites

- **Python 3.7 or higher** installed on your computer
- **pip** (Python package manager)
- **Git** (optional, for cloning the repository)

---

## 🚀 Step-by-Step Installation

### Step 1: Clone or Download the Repository

**Option A: Using Git (Recommended)**
```bash
git clone https://github.com/28arpit18/water-disease-detection-aiml.git
cd water-disease-detection-aiml
```

**Option B: Download ZIP**
- Go to https://github.com/28arpit18/water-disease-detection-aiml
- Click "Code" → "Download ZIP"
- Extract the ZIP file
- Open terminal/command prompt in the extracted folder

---

### Step 2: Create a Virtual Environment (Optional but Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- **aiml** - The AIML interpreter library

---

### Step 4: Verify Installation

```bash
python -c "import aiml; print('AIML installed successfully!')"
```

You should see: `AIML installed successfully!`

---

### Step 5: Run the Program

```bash
python main.py
```

You should see a menu with options to:
1. Generate random water sample
2. Enter custom water parameters
3. Exit

---

## ⚠️ Troubleshooting

### Issue 1: "Python not found" or "pip not found"

**Solution:**
- Make sure Python is installed: `python --version`
- If not installed, download from https://www.python.org/downloads/
- During installation, CHECK the box: "Add Python to PATH"
- Restart your terminal/command prompt

### Issue 2: "ModuleNotFoundError: No module named 'aiml'"

**Solution:**
```bash
# Make sure you're in the project directory
cd water-disease-detection-aiml

# Reinstall dependencies
pip install -r requirements.txt

# Or install directly
pip install aiml
```

### Issue 3: "Permission denied" (macOS/Linux)

**Solution:**
```bash
# Give execute permission to the script
chmod +x main.py

# Then run it
python main.py
```

### Issue 4: Virtual Environment Issues

**Solution:**
```bash
# Deactivate current environment
deactivate

# Remove and recreate virtual environment
rm -rf venv  # or rmdir venv (Windows)
python -m venv venv

# Activate again and install dependencies
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

---

## 📚 Next Steps

1. Read `CODE_EXPLANATION.md` to understand the code
2. Review `PRESENTATION.md` for presentation tips
3. Check `main.py` to see the implementation
4. Explore `aiml_files/` to understand AIML patterns

---

## ✅ Verification Checklist

- [ ] Python 3.7+ installed
- [ ] pip working correctly
- [ ] Repository cloned/downloaded
- [ ] Virtual environment created (optional)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Python AIML module imported successfully
- [ ] `main.py` runs without errors

---

**If you've completed all steps, you're ready to start! 🎉**
