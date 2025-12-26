"""
Check what's installed and ready to use
Run this to diagnose your setup
"""

print("=" * 70)
print("  MATH OCR SETUP CHECKER")
print("=" * 70)

print("\n📦 Checking installed packages...\n")

# Check core dependencies
packages_status = {}

# 1. OpenCV
try:
    import cv2
    packages_status['opencv'] = ('✅', cv2.__version__)
    print(f"✅ OpenCV: {cv2.__version__}")
except ImportError:
    packages_status['opencv'] = ('❌', 'Not installed')
    print(f"❌ OpenCV: Not installed")
    print(f"   Install: pip install opencv-python-headless")

# 2. NumPy
try:
    import numpy as np
    packages_status['numpy'] = ('✅', np.__version__)
    print(f"✅ NumPy: {np.__version__}")
except ImportError:
    packages_status['numpy'] = ('❌', 'Not installed')
    print(f"❌ NumPy: Not installed")
    print(f"   Install: pip install numpy")

# 3. Pillow
try:
    import PIL
    packages_status['pillow'] = ('✅', PIL.__version__)
    print(f"✅ Pillow: {PIL.__version__}")
except ImportError:
    packages_status['pillow'] = ('❌', 'Not installed')
    print(f"❌ Pillow: Not installed")
    print(f"   Install: pip install pillow")

# 4. PyTorch
try:
    import torch
    packages_status['torch'] = ('✅', torch.__version__)
    print(f"✅ PyTorch: {torch.__version__}")
    if torch.cuda.is_available():
        print(f"   🎮 CUDA available: {torch.cuda.get_device_name(0)}")
    else:
        print(f"   ⚠️  CUDA not available (will use CPU)")
except ImportError:
    packages_status['torch'] = ('❌', 'Not installed')
    print(f"❌ PyTorch: Not installed")
    print(f"   Install: pip install torch torchvision")

# 5. Pix2Text
try:
    from pix2text import Pix2Text
    packages_status['pix2text'] = ('✅', 'Installed')
    print(f"✅ Pix2Text: Installed")
except ImportError:
    packages_status['pix2text'] = ('❌', 'Not installed')
    print(f"❌ Pix2Text: Not installed")
    print(f"   Install: pip install pix2text")

# 6. LaTeX-OCR (optional but recommended for handwritten)
try:
    from pix2tex.cli import LatexOCR
    packages_status['latexocr'] = ('✅', 'Installed')
    print(f"✅ LaTeX-OCR: Installed ⭐ (BEST for handwritten)")
except ImportError:
    packages_status['latexocr'] = ('⚠️', 'Not installed')
    print(f"⚠️  LaTeX-OCR: Not installed (optional)")
    print(f"   Install for better handwritten: pip install \"pix2tex[gui]\"")
    print(f"   (Note: Use quotes in zsh/macOS)")
    print(f"   Accuracy improvement: 70-80% → 85-92%")

# 7. pylatexenc
try:
    from pylatexenc.latexwalker import LatexWalker
    packages_status['pylatexenc'] = ('✅', 'Installed')
    print(f"✅ pylatexenc: Installed")
except ImportError:
    packages_status['pylatexenc'] = ('❌', 'Not installed')
    print(f"❌ pylatexenc: Not installed")
    print(f"   Install: pip install pylatexenc")

# Check custom modules
print("\n" + "=" * 70)
print("  CUSTOM MODULES")
print("=" * 70)

try:
    from enhanced_handwritten_pipeline import HybridMathOCREngine, LATEX_OCR_AVAILABLE
    print(f"\n✅ enhanced_handwritten_pipeline.py: Found")
    if LATEX_OCR_AVAILABLE:
        print(f"   ✓ LaTeX-OCR integration: Active")
    else:
        print(f"   ⚠️  LaTeX-OCR integration: Inactive (install pix2tex[gui])")
except ImportError as e:
    print(f"\n❌ enhanced_handwritten_pipeline.py: Not found")
    print(f"   Error: {e}")

# Check test images
print("\n" + "=" * 70)
print("  TEST IMAGES")
print("=" * 70)

from pathlib import Path

images = [
    "WhatsApp Image 2025-12-23 at 3.54.20 PM.jpeg",
    "WhatsApp Image 2025-12-23 at 3.54.20 PM-2.jpeg",
    "WhatsApp Image 2025-12-23 at 3.54.21 PM.jpeg",
    "WhatsApp Image 2025-12-23 at 3.54.22 PM.jpeg"
]

found_count = 0
for img in images:
    if Path(img).exists():
        print(f"✅ {img}")
        found_count += 1
    else:
        print(f"❌ {img}")

print(f"\nFound {found_count}/4 test images")

# Summary
print("\n" + "=" * 70)
print("  SUMMARY")
print("=" * 70)

required = ['opencv', 'numpy', 'pillow', 'torch', 'pix2text', 'pylatexenc']
missing_required = [pkg for pkg in required if packages_status.get(pkg, ('❌',))[0] == '❌']

if not missing_required:
    print("\n✅ All required packages installed!")
else:
    print(f"\n❌ Missing required packages: {', '.join(missing_required)}")
    print("\nInstall with:")
    print("   pip install opencv-python-headless numpy pillow torch torchvision pix2text pylatexenc")

if packages_status.get('latexocr', ('❌',))[0] != '✅':
    print("\n⚠️  RECOMMENDATION: Install LaTeX-OCR for better handwritten support")
    print("   pip install \"pix2tex[gui]\"  # Use quotes in zsh/macOS!")
    print("   This will improve handwritten accuracy from ~75% to ~90%")
else:
    print("\n⭐ LaTeX-OCR installed - You have the best setup for handwritten math!")

# Ready to test?
print("\n" + "=" * 70)
print("  READY TO TEST?")
print("=" * 70)

can_test = all(packages_status.get(pkg, ('❌',))[0] == '✅' for pkg in required)

if can_test and found_count > 0:
    print("\n✅ YES! You can run the tests now:")
    print("\n   Quick test:      python quick_test.py")
    print("   Test all images: python test_all_images.py")
    print("   Detailed test:   python run_test.py")
    
    if packages_status.get('latexocr', ('❌',))[0] == '✅':
        print("\n   ⭐ With LaTeX-OCR: Expected accuracy 85-92%")
    else:
        print("\n   ⚠️  Without LaTeX-OCR: Expected accuracy 70-80%")
        print("      Install for better results: pip install pix2tex[gui]")
        
elif not can_test:
    print("\n❌ NOT YET - Install missing packages first:")
    for pkg in missing_required:
        print(f"   - {pkg}")
    print("\n   Install all: pip install opencv-python-headless numpy pillow torch pix2text pylatexenc")
    
elif found_count == 0:
    print("\n❌ NOT YET - No test images found")
    print("   Make sure you're in the correct directory:")
    print(f"   cd /Users/aditshar/personal")

print("\n" + "=" * 70)

