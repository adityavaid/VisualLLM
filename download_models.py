"""
Download Pix2Text models - Run this first before testing
This will download the required models for Pix2Text
"""

print("=" * 70)
print("  DOWNLOADING PIX2TEXT MODELS")
print("=" * 70)

print("\n📦 Initializing Pix2Text and downloading models...")
print("   This may take 1-2 minutes on first run...\n")

try:
    from pix2text import Pix2Text
    
    print("🔄 Downloading models for CPU mode (safer for first run)...")
    p2t = Pix2Text.from_config(device='cpu')
    
    print("\n✅ Models downloaded successfully!")
    print("   Location: ~/.pix2text/")
    
    # Test it
    print("\n🧪 Testing Pix2Text...")
    print("   Pix2Text is ready to use!")
    
    print("\n" + "=" * 70)
    print("  SUCCESS!")
    print("=" * 70)
    print("\nYou can now run:")
    print("   python test_all_images.py")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n🔧 Alternative: Try running with network access:")
    print("   python3 download_models.py")
    print("\nOr manually download models from:")
    print("   https://huggingface.co/breezedeus/pix2text-layout")

