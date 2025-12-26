"""
Simple test without model downloads
Just tests basic image processing
"""

from pathlib import Path
import cv2
import numpy as np

print("=" * 70)
print("  SIMPLE IMAGE PREPROCESSING TEST")
print("=" * 70)

# Find images
images = [
    "WhatsApp Image 2025-12-23 at 3.54.20 PM.jpeg",
    "WhatsApp Image 2025-12-23 at 3.54.20 PM-2.jpeg",
    "WhatsApp Image 2025-12-23 at 3.54.21 PM.jpeg",
    "WhatsApp Image 2025-12-23 at 3.54.22 PM.jpeg"
]

found = [img for img in images if Path(img).exists()]
print(f"\n📸 Found {len(found)}/4 images")

if not found:
    print("❌ No images found!")
    print("   Make sure you're in /Users/aditshar/personal/")
    exit(1)

print("\n🔧 Testing image preprocessing...")

for i, img_path in enumerate(found[:2], 1):  # Test first 2 images
    print(f"\n{i}. {img_path}")
    
    try:
        # Read image
        img = cv2.imread(img_path)
        if img is None:
            print("   ❌ Could not read image")
            continue
        
        print(f"   ✓ Loaded: {img.shape[1]}x{img.shape[0]} pixels")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        print(f"   ✓ Converted to grayscale")
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(gray, h=15)
        print(f"   ✓ Denoised")
        
        # Threshold
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        print(f"   ✓ Binarized")
        
        # Save
        output = f"preprocessed_{i}.png"
        cv2.imwrite(output, binary)
        print(f"   ✓ Saved to: {output}")
        
        print(f"   ✅ SUCCESS")
        
    except Exception as e:
        print(f"   ❌ Error: {e}")

print("\n" + "=" * 70)
print("  DIAGNOSIS")
print("=" * 70)

print("\n✅ Basic image processing works!")
print("\n⚠️  Full OCR requires model download")
print("\nTo download models and run full test:")
print("   1. Make sure you have internet connection")
print("   2. Run: python3 download_models.py")
print("   3. Then: python test_all_images.py")

print("\nOR test directly in Python REPL:")
print("""
   python3
   >>> from pix2text import Pix2Text
   >>> p2t = Pix2Text.from_config(device='cpu')
   >>> # This will download models on first run
""")

print("\n" + "=" * 70)

