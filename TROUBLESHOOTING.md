# 🔧 Troubleshooting Guide

## ❌ Error: FileNotFoundError - Model Not Found

### Error Message:
```
FileNotFoundError: [Errno 2] No such file or directory: 
'/Users/aditshar/.pix2text/1.1/layout-docyolo/doclayout_yolo_docstructbench_imgsz1024.pt'
```

### What This Means:
Pix2Text needs to download model files on first run, but the download failed or hasn't happened yet.

---

## ✅ SOLUTION 1: Download Models (Recommended)

Run this command with internet access:

```bash
python3 -c "from pix2text import Pix2Text; Pix2Text.from_config(device='cpu')"
```

This will:
- ✓ Download required models (~200MB)
- ✓ Save them to `~/.pix2text/`
- ✓ Take 1-2 minutes on first run
- ✓ Only needed once

**After models download, run:**
```bash
python test_all_images.py
```

---

## ✅ SOLUTION 2: Simple Test First

Test image preprocessing without full OCR:

```bash
python simple_test.py
```

This will:
- ✓ Test basic image processing
- ✓ Show your images are readable
- ✓ Create preprocessed versions
- ✓ No model download needed

---

## ✅ SOLUTION 3: Manual Model Download

If automatic download fails:

### Step 1: Create directory
```bash
mkdir -p ~/.pix2text/1.1/layout-docyolo
```

### Step 2: Download model manually
Visit: https://huggingface.co/breezedeus/pix2text-layout

Download: `doclayout_yolo_docstructbench_imgsz1024.pt`

### Step 3: Move to correct location
```bash
mv ~/Downloads/doclayout_yolo_docstructbench_imgsz1024.pt ~/.pix2text/1.1/layout-docyolo/
```

---

## ✅ SOLUTION 4: Use Without Layout Detection

Create a simpler config that doesn't require layout models:

```python
from pix2text import Pix2Text

# Initialize without layout detection (faster, no model download)
p2t = Pix2Text.from_config(
    config={"layout": {"enable": False}},
    device='cpu'
)

# Now test
result = p2t.recognize('your_image.jpg')
print(result)
```

---

## 🔍 Check What's Installed

```bash
# Check if pix2text is installed
python3 -c "import pix2text; print(f'Pix2Text version: {pix2text.__version__}')"

# Check models directory
ls -la ~/.pix2text/

# If directory doesn't exist:
mkdir -p ~/.pix2text/1.1/layout-docyolo
```

---

## 🌐 Network Issues?

### If you're behind a proxy:
```bash
export HTTP_PROXY=your_proxy
export HTTPS_PROXY=your_proxy
python3 download_models.py
```

### If GitHub/HuggingFace is blocked:
Download models manually from alternative source and place in `~/.pix2text/`

---

## 🎯 Quick Diagnostic

Run each command to find the issue:

```bash
# 1. Check Python
python3 --version

# 2. Check pix2text
python3 -c "import pix2text; print('OK')"

# 3. Check OpenCV
python3 -c "import cv2; print('OK')"

# 4. Check models directory
ls ~/.pix2text/

# 5. Test simple preprocessing
python simple_test.py
```

---

## 📝 Expected First Run

When you first initialize Pix2Text:

```
🚀 Initializing Pix2Text...
   Downloading layout model... (1-2 minutes)
   Downloading OCR model...
   Downloading text recognition model...
✅ Models downloaded!
```

**This only happens once!** After models are downloaded, startup is fast.

---

## 🆘 Still Having Issues?

### Option 1: Use Google Colab
Upload the notebook `math_ocr_pipeline.ipynb` to Google Colab where:
- ✅ All packages pre-installed
- ✅ Models download automatically
- ✅ Free GPU available

### Option 2: Minimal Test
```bash
python simple_test.py
```
Just tests image preprocessing without OCR.

### Option 3: Skip Pix2Text
Use only OpenCV preprocessing:
```python
import cv2
img = cv2.imread('image.jpg', cv2.IMREAD_GRAYSCALE)
# ... your preprocessing ...
```

---

## ✅ SUCCESS Indicators

You'll know models are downloaded when:
1. No FileNotFoundError
2. Initialization takes <5 seconds (not minutes)
3. `ls ~/.pix2text/` shows model files

---

## 🚀 Next Steps After Fix

Once models are downloaded:

```bash
# 1. Test all images
python test_all_images.py

# 2. Check results
cat test_results.txt

# 3. Install LaTeX-OCR for better handwritten
pip install "pix2tex[gui]"
```

---

## 📊 Storage Requirements

- Pix2Text models: ~200MB
- LaTeX-OCR models: ~50MB
- Total: ~250MB in `~/.pix2text/` and `~/.cache/huggingface/`

---

## 💡 Pro Tips

1. **First run requires internet** - Models must download
2. **Subsequent runs work offline** - Models cached locally
3. **Use 'cpu' for first run** - More stable than 'cuda' for downloads
4. **Be patient** - First initialization takes 1-2 minutes
5. **Check disk space** - Need at least 500MB free

---

## 🎯 Recommended Flow

```bash
# Step 1: Ensure internet access
ping google.com

# Step 2: Download models (one-time, ~2 min)
python3 -c "from pix2text import Pix2Text; print('Downloading...'); p=Pix2Text.from_config(device='cpu'); print('✅ Done!')"

# Step 3: Test your images
python test_all_images.py

# Step 4: Install LaTeX-OCR for better results
pip install "pix2tex[gui]"
```

---

**Most Common Fix:**
```bash
# Just run this with internet connection:
python3 -c "from pix2text import Pix2Text; Pix2Text.from_config(device='cpu')"
```

This downloads all models, then you're ready to test! 🎉

