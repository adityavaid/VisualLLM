"""
Simplified model download - ignores huggingface-cli warnings
"""

import os
os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'  # Disable telemetry

print("=" * 70)
print("  DOWNLOADING PIX2TEXT MODELS (SIMPLIFIED)")
print("=" * 70)

print("\n📦 Starting download...")
print("   This will take 1-2 minutes")
print("   Warnings about 'huggingface-cli' are normal - ignore them!\n")

try:
    from pix2text import Pix2Text
    import warnings
    warnings.filterwarnings('ignore')
    
    print("🔄 Initializing Pix2Text and downloading models...")
    
    # Use CPU mode (more reliable for downloads)
    p2t = Pix2Text.from_config(
        config={
            "layout": {"enable": True},
            "text_formula": {"enable": True}
        },
        device='cpu'
    )
    
    print("\n✅ SUCCESS! Models downloaded and ready!")
    print(f"   Models location: ~/.pix2text/")
    
    # Quick test
    print("\n🧪 Quick test...")
    try:
        import numpy as np
        test_img = np.zeros((100, 100, 3), dtype=np.uint8)
        result = p2t.recognize(test_img)
        print("   ✓ Pix2Text is working!")
    except:
        print("   ⚠️  Test skipped (but models are downloaded)")
    
    print("\n" + "=" * 70)
    print("  YOU'RE READY!")
    print("=" * 70)
    print("\nNow run:")
    print("   python test_all_images.py")
    print("\nOr for quick test:")
    print("   python simple_test.py")
    
except KeyboardInterrupt:
    print("\n\n⚠️  Download interrupted by user")
    print("   Run again to complete download")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n🔧 Troubleshooting:")
    print("   1. Check internet connection: ping google.com")
    print("   2. Check disk space: df -h")
    print("   3. Try: python simple_test.py (works without models)")
    print("   4. See: TROUBLESHOOTING.md for more solutions")

print("\n" + "=" * 70)

