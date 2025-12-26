"""
Quick test - Just run: python quick_test.py
"""

IMAGE = "WhatsApp Image 2025-12-23 at 3.54.20 PM.jpeg"

print("🚀 Testing handwritten math image...")
print(f"📸 Image: {IMAGE}\n")

# Check if image exists
from pathlib import Path
if not Path(IMAGE).exists():
    print(f"❌ Image not found: {IMAGE}")
    print(f"   Current directory: {Path.cwd()}")
    print("\n   Available images:")
    for img in Path.cwd().glob("*.jpeg"):
        print(f"      - {img.name}")
    exit(1)

print("=" * 60)
print("METHOD 1: Enhanced Pipeline (LaTeX-OCR) ⭐ RECOMMENDED")
print("=" * 60)

try:
    from enhanced_handwritten_pipeline import HybridMathOCREngine, LATEX_OCR_AVAILABLE
    
    if LATEX_OCR_AVAILABLE:
        print("\n✓ Using LaTeX-OCR for best handwritten accuracy")
    else:
        print("\n⚠️  LaTeX-OCR not available, using Pix2Text only")
    
    engine = HybridMathOCREngine(device='cuda')
    latex, confidence = engine.recognize_handwritten_equation(IMAGE)
    
    print(f"\n✅ Result: {latex}")
    print(f"📊 Confidence: {confidence:.2%}")
    
    if confidence > 0.85:
        print("⭐ Excellent quality!")
    elif confidence > 0.70:
        print("✓ Good quality")
    else:
        print("⚠️  Needs review")
    
    print("\nExpected: A = π r², r = radius")
    
except ImportError:
    print("\n⚠️  LaTeX-OCR not installed")
    print("Install: pip install pix2tex[gui]")
    print("\nTrying standard pipeline...\n")
    
    print("=" * 60)
    print("METHOD 2: Standard Pipeline (Pix2Text)")
    print("=" * 60)
    
    try:
        from pix2text import Pix2Text
        import cv2
        import numpy as np
        
        # Preprocess
        img = cv2.imread(IMAGE, cv2.IMREAD_GRAYSCALE)
        denoised = cv2.fastNlMeansDenoising(img, h=15)
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        cv2.imwrite("temp_preprocessed.png", binary)
        
        # OCR
        p2t = Pix2Text.from_config(device='cuda')
        result = p2t.recognize("temp_preprocessed.png", return_text=True)
        
        print(f"\n✅ Result: {result}")
        print("📊 Confidence: ~75% (estimated for handwritten)")
        print("\n⚠️  Note: Standard pipeline has lower handwritten accuracy")
        print("   For better results: pip install pix2tex[gui]")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have installed:")
        print("   pip install pix2text opencv-python-headless")

except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("💡 Tips:")
print("   - For best results: pip install pix2tex[gui]")
print("   - Image has text + formula + diagram")
print("   - Crop to just formula for higher accuracy")
print("=" * 60)

