# COPY-PASTE COMMANDS - Quick Reference

## Step-by-Step Installation & Execution

### STEP 1: Open Terminal
```
Press: Ctrl + ~ (backtick) in VS Code
OR: Terminal → New Terminal
```

### STEP 2: Navigate to Project
```bash
cd C:\Users\haris\OneDrive\Desktop\colon-cancer-classification
```

### STEP 3: Create Virtual Environment
```bash
python -m venv venv
```

### STEP 4: Activate Virtual Environment
```bash
venv\Scripts\activate
```
*You should see (venv) prefix in terminal*

### STEP 5: Install Dependencies
```bash
pip install -r requirements.txt
```
*This takes 3-5 minutes*

### STEP 6: Verify Setup (Optional)
```bash
python check_setup.py
```
*Should show ✓ for all checks*

---

## MODEL TRAINING

### Command to Train
```bash
python train_model.py
```

### What Happens
1. Loads images from dataset
2. Builds CNN model
3. Trains for up to 50 epochs
4. Saves model to `model/colon_cancer_cnn.h5`

### Time Required
- Small dataset (5000 images): 30-45 minutes
- Large dataset (10000+ images): 60+ minutes
- With GPU: 10-20 minutes
- With CPU: 60+ minutes

### Expected Output
```
============================================================
LOADING DATASET
============================================================
Loading class: colon_n (Label: 0)
Loaded 5000 images from colon_n
Loading class: colon_aca (Label: 1)
Loaded 5000 images from colon_aca
...
============================================================
TRAINING MODEL
============================================================
Epoch 1/50
...
✓ Model saved to model/colon_cancer_cnn.h5
```

---

## RUNNING WEB APPLICATION

### Command to Run
```bash
python app.py
```

### What Happens
1. Loads trained model
2. Starts Flask server
3. Server runs on http://localhost:5000

### Expected Output
```
============================================================
STARTING FLASK APPLICATION
============================================================
✓ Model loaded successfully
Starting Flask server...
Open browser and go to: http://localhost:5000
```

### Access the App
1. Open browser
2. Go to: `http://localhost:5000`
3. Click "Start Analysis"
4. Upload an image
5. View results

---

## TROUBLESHOOTING COMMANDS

### Clear Virtual Environment
```bash
# Remove venv folder and recreate
rmdir /s venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Force Reinstall Dependencies
```bash
pip install -r requirements.txt --force-reinstall
```

### Check Python Version
```bash
python --version
```

### List Installed Packages
```bash
pip list
```

### Check if TensorFlow Sees GPU
```bash
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

### Kill Flask Server (if stuck)
```bash
# Find process on port 5000
netstat -ano | findstr :5000

# Kill process (replace PID)
taskkill /PID <PID> /F

# Or change port in app.py line 305
```

---

## FULL AUTOMATED SETUP (All-in-One)

### For Windows Users
**Option 1: Run Batch File**
```bash
setup.bat
```

**Option 2: Manual Commands**
```bash
cd C:\Users\haris\OneDrive\Desktop\colon-cancer-classification
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
echo Setup Complete! Now run: python train_model.py
pause
```

---

## QUICK WORKFLOW

### First Time (Full Setup)
```bash
# 1. Activate environment
venv\Scripts\activate

# 2. Verify (takes 30 seconds)
python check_setup.py

# 3. Train model (takes 30-60 minutes)
python train_model.py

# 4. Run app (starts immediately)
python app.py

# 5. Open browser
http://localhost:5000
```

### Subsequent Times (Just Run App)
```bash
# 1. Activate environment
venv\Scripts\activate

# 2. Run app
python app.py

# 3. Open browser
http://localhost:5000
```

---

## DEVELOPMENT WORKFLOW

### In VS Code

**Option 1: Run Python File**
1. Open file (e.g., app.py)
2. Right-click → "Run Python File in Terminal"
3. Or press Ctrl+F5

**Option 2: Debug Mode**
1. Open file
2. Set breakpoints (click line numbers)
3. Press F5 to start debugging
4. Use Debug panel to step through

**Option 3: Terminal**
1. Press Ctrl+~ to open terminal
2. Type commands directly

---

## USEFUL SHORTCUTS

### Windows Terminal
```
Ctrl+C          Stop running process
Ctrl+L          Clear terminal
Ctrl+~          Open/Close terminal in VS Code
Ctrl+Shift+P    VS Code command palette
F5              Debug/Run
Ctrl+F5         Run without debug
```

---

## VERIFY EVERYTHING WORKS

### Test 1: Check Environment
```bash
python check_setup.py
```
Should show ✓ for all items

### Test 2: Check Model Exists
```bash
dir model\
```
Should show `colon_cancer_cnn.h5` (after training)

### Test 3: Check Dataset
```bash
dir C:\Users\haris\OneDrive\Desktop\Cancer_Prediction\lung_colon_image_set\colon_image_sets
```
Should show `colon_n` and `colon_aca` folders

### Test 4: Run Flask Health Check
```bash
curl http://localhost:5000/health
```
Should return JSON with model status

---

## FILE OPERATIONS

### View Project Structure
```bash
# Windows
tree /F

# Show only Python files
dir /s *.py

# Show model
dir model\*.h5
```

### Check File Sizes
```bash
# Model size
dir model\colon_cancer_cnn.h5

# Dataset sizes
dir /s C:\Users\haris\OneDrive\Desktop\Cancer_Prediction\lung_colon_image_set\colon_image_sets
```

---

## CONFIGURATION CHANGES

### Change Model Training Parameters
File: `train_model.py` (line 20-23)
```python
BATCH_SIZE = 16      # Reduce if out of memory (was 32)
EPOCHS = 100         # Increase for better accuracy (was 50)
IMG_SIZE = 224       # Keep at 224
```

### Change Flask Port
File: `app.py` (last line)
```python
app.run(port=5001)   # Change from 5000 to 5001
```

### Change Dataset Path
File: `train_model.py` (line 20)
```python
DATASET_PATH = r"C:\Your\New\Path\Here"
```

---

## MONITORING TRAINING

### During Training
```bash
# In terminal, watch output
# Should see: Epoch X/50, loss: Y, accuracy: Z

# Training is done when:
# - Reaches 50 epochs, OR
# - EarlyStopping triggers (patience=10)
```

### After Training
```bash
# Check output files
confusion_matrix.png     # Model performance visualization
training_history.png     # Loss and accuracy plots
model/colon_cancer_cnn.h5  # Trained model
```

---

## WEB APP WORKFLOW

### When App is Running
```
1. http://localhost:5000       → Home page
2. http://localhost:5000/upload → Upload image
3. http://localhost:5000/result → View results
4. http://localhost:5000/health → API status
```

### To Stop App
```bash
Press: Ctrl+C in terminal
```

### To Restart App
```bash
python app.py
```

---

## DEPLOYMENT CHECKLIST

Before deploying to production:

- [ ] Model trained and saved
- [ ] All tests passing
- [ ] README.md reviewed
- [ ] Database connections verified
- [ ] Error handling tested
- [ ] File permissions set correctly
- [ ] Dependencies pinned in requirements.txt
- [ ] Sensitive data removed from code
- [ ] Load testing completed

---

## QUICK REFERENCE TABLE

| Task | Command | Time |
|------|---------|------|
| Setup environment | `pip install -r requirements.txt` | 3-5 min |
| Verify setup | `python check_setup.py` | 1 min |
| Train model | `python train_model.py` | 30-60 min |
| Run app | `python app.py` | Instant |
| Stop app | `Ctrl+C` | 1 sec |
| Clear cache | `pip cache purge` | 2 min |
| Reinstall deps | `pip install -r requirements.txt --force-reinstall` | 5 min |

---

## COMMON MISTAKES TO AVOID

❌ **Don't forget to:**
- Activate virtual environment: `venv\Scripts\activate`
- Train model before running app: `python train_model.py`
- Check dataset path is correct

❌ **Don't use:**
- `python app.py` outside virtual environment
- Same terminal for multiple tasks
- Old Python (use 3.8+)

❌ **Don't ignore:**
- Error messages in terminal
- Disk space requirements
- Memory constraints

---

**Ready to get started? Copy the commands above and run them in order!**

Questions? Check: README.md | QUICKSTART.md | PROJECT_SUMMARY.md
