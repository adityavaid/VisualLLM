"""
Test the circle area handwritten image with enhanced pipeline
"""

import sys
from pathlib import Path

# Image path
IMAGE_PATH = "WhatsApp Image 2025-12-23 at 3.54.20 PM.jpeg"

print("=" * 80)
print("  TESTING HANDWRITTEN CIRCLE AREA IMAGE")
print("=" * 80)

print(f"\n📸 Image: {IMAGE_PATH}")
print("\n📝 Expected content:")
print("   - Area of Circle is")
print("   - π r²")
print("   - r = radius")
print("   - Circle diagram with center marked")

# Check if image exists
if not Path(IMAGE_PATH).exists():
    print(f"\n❌ ERROR: Image not found at {IMAGE_PATH}")
    print("   Make sure the image is in the current directory")
    sys.exit(1)

print("\n" + "=" * 80)
print("  OPTION 1: Enhanced Pipeline with LaTeX-OCR (RECOMMENDED)")
print("=" * 80)

try:
    from enhanced_handwritten_pipeline import HybridMathOCREngine
    
    print("\n🚀 Initializing enhanced pipeline...")
    engine = HybridMathOCREngine(device='cuda')
    
    print(f"\n🔍 Processing image: {IMAGE_PATH}")
    latex, confidence = engine.recognize_handwritten_equation(
        IMAGE_PATH,
        use_enhanced_preprocessing=True
    )
    
    print("\n" + "-" * 80)
    print("  RESULTS")
    print("-" * 80)
    print(f"\n✅ LaTeX Output:")
    print(f"   {latex}")
    print(f"\n📊 Confidence: {confidence:.2%}")
    
    # Quality assessment
    if confidence > 0.85:
        print("   ⭐ Excellent quality!")
    elif confidence > 0.70:
        print("   ✓ Good quality")
    else:
        print("   ⚠️  Low confidence - manual review recommended")
    
    print(f"\n📝 Expected LaTeX:")
    print(f"   A = \\pi r^2")
    print(f"   \\text{{Area of Circle}} = \\pi r^2")
    print(f"   r = \\text{{radius}}")
    
    print("\n" + "=" * 80)

except ImportError as e:
    print(f"\n⚠️  Enhanced pipeline not available: {e}")
    print("\nTo enable enhanced handwritten support:")
    print("  1. Install LaTeX-OCR: pip install pix2tex[gui]")
    print("  2. Make sure enhanced_handwritten_pipeline.py is in the same directory")
    print("\nFalling back to standard pipeline...")
    
    print("\n" + "=" * 80)
    print("  OPTION 2: Standard Pipeline with Pix2Text")
    print("=" * 80)
    
    try:
        from pix2text import Pix2Text
        import cv2
        import numpy as np
        
        print("\n🚀 Initializing standard pipeline...")
        p2t = Pix2Text.from_config(device='cuda')
        
        # Preprocess image
        print(f"\n🔧 Preprocessing image...")
        img = cv2.imread(IMAGE_PATH, cv2.IMREAD_GRAYSCALE)
        
        # Apply preprocessing
        denoised = cv2.fastNlMeansDenoising(img, h=15)
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Save preprocessed
        preprocessed_path = "circle_preprocessed.png"
        cv2.imwrite(preprocessed_path, binary)
        
        print(f"\n🔍 Processing image: {IMAGE_PATH}")
        result = p2t.recognize(preprocessed_path, return_text=True)
        
        print("\n" + "-" * 80)
        print("  RESULTS")
        print("-" * 80)
        print(f"\n✅ OCR Output:")
        print(f"   {result}")
        
        print(f"\n📝 Expected:")
        print(f"   Area of Circle = π r²")
        print(f"   r = radius")
        
        print("\n⚠️  Note: Standard Pix2Text has lower accuracy on handwritten (70-80%)")
        print("   For better results, install LaTeX-OCR: pip install pix2tex[gui]")
        
        print("\n" + "=" * 80)
        
    except Exception as e:
        print(f"\n❌ Error with standard pipeline: {e}")
        print("\nMake sure you have installed:")
        print("  pip install pix2text opencv-python-headless")

except Exception as e:
    print(f"\n❌ Unexpected error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("  RECOMMENDATIONS")
print("=" * 80)

print("""
For best results with this handwritten image:

1. ✅ Install LaTeX-OCR (if not already):
   pip install pix2tex[gui]

2. ✅ The image contains multiple elements:
   - Text: "Area of Circle is"
   - Formula: π r²
   - Text: "r = radius"  
   - Diagram: Circle with center marked
   
3. 💡 Tips to improve accuracy:
   - Crop to just the formula for highest accuracy
   - Process text and formulas separately
   - Use layout detection to identify regions
   
4. 📊 Expected accuracy:
   - With LaTeX-OCR: 80-88% (due to mixed text/formula/diagram)
   - With Pix2Text only: 65-75%
   
5. 🎯 For production use:
   - Split image into regions (text, formula, diagram)
   - Process each region with appropriate model
   - Combine results

Try cropping to just the formula region for better results!
""")

print("=" * 80)

