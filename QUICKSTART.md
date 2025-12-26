# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Open in Google Colab

1. Go to [Google Colab](https://colab.research.google.com/)
2. Click **File → Upload notebook**
3. Upload `math_ocr_pipeline.ipynb`
4. Set runtime to GPU: **Runtime → Change runtime type → GPU**

### Step 2: Run Setup Cells

Run the first two code cells to install dependencies:
- Cell 1: Installation (takes ~2-3 minutes)
- Cell 2: Import packages

### Step 3: Run All Setup Code

Execute cells 3-21 (all the class definitions). These set up:
- Data structures
- Image preprocessor
- LaTeX cleaner
- OCR engine
- Batch processor
- Main pipeline

### Step 4: Upload Your Image

```python
from google.colab import files
uploaded = files.upload()

# Get the filename
image_path = list(uploaded.keys())[0]
print(f"Uploaded: {image_path}")
```

### Step 5: Process!

```python
# Initialize pipeline
pipeline = MathOCRPipeline(device='cuda', output_dir='./output')

# Process your image
result = pipeline.process_single_image(
    image_path=image_path,
    handwritten=False,  # Change to True for handwritten math
    show_confidence=True
)

# View output
print("\nLaTeX Output:")
print(result.latex_output)
```

### Step 6: Download Results

```python
from google.colab import files

# Download the LaTeX file
files.download('./output/output.tex')

# Download preprocessed image (optional)
if result.preprocessed_image_path:
    files.download(result.preprocessed_image_path)
```

## 📊 Check Quality

```python
analyze_quality(result)
```

This shows:
- Average confidence score
- Block type breakdown
- Low-confidence warnings
- Validation errors
- Recommendations

## 🎯 Common Use Cases

### Use Case 1: Single Math Problem

```python
# For a single equation or problem
result = pipeline.process_single_image('problem.png')

# Get just the LaTeX (no file)
latex = result.latex_output
print(latex)
```

### Use Case 2: Textbook Chapter (Multiple Images)

```python
# Upload multiple images
from google.colab import files
uploaded = files.upload()

image_paths = list(uploaded.keys())

# Process all and merge
output = pipeline.process_multiple_images(
    image_paths=image_paths,
    merge=True,
    handwritten=False
)

# Download merged file
files.download(output)
```

### Use Case 3: PDF Textbook

```python
# Upload PDF
from google.colab import files
uploaded = files.upload()
pdf_path = list(uploaded.keys())[0]

# Process PDF
output = pipeline.process_pdf(
    pdf_path=pdf_path,
    pages=None,  # Process all pages
    handwritten=False
)

# Download result
files.download(output)
```

### Use Case 4: Handwritten Notes

```python
# Use handwritten mode for better accuracy
result = pipeline.process_single_image(
    image_path='handwritten_notes.jpg',
    handwritten=True,  # Important!
    show_confidence=True
)

# Check quality
analyze_quality(result)

# Manual review recommended for low confidence blocks
for block in result.blocks:
    if block.confidence < 0.7:
        print(f"\nLow confidence block:")
        print(f"Type: {block.block_type}")
        print(f"Confidence: {block.confidence:.2%}")
        print(f"Content: {block.content}")
```

## 🔧 Troubleshooting

### Issue: Low Accuracy

**Try:**
```python
# Enable handwritten mode
result = pipeline.process_single_image(
    image_path='your_image.png',
    handwritten=True
)
```

### Issue: LaTeX Won't Compile

**Check validation errors:**
```python
if result.validation_errors:
    print("Errors found:")
    for error in result.validation_errors:
        print(f"  - {error}")
```

**Manual fix:**
```python
# Edit the output
fixed_latex = result.latex_output.replace("bad_pattern", "good_pattern")

# Save corrected version
with open('./output/corrected.tex', 'w') as f:
    f.write(fixed_latex)
```

### Issue: Missing Math

**Check blocks:**
```python
print(f"Total blocks: {len(result.blocks)}")
for i, block in enumerate(result.blocks):
    print(f"{i+1}. {block.block_type}: {block.content[:50]}...")
```

If math is classified as text, it might need better preprocessing.

### Issue: Slow Processing

**Check GPU:**
```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None'}")
```

Make sure you've set runtime to GPU in Colab.

## 📝 Tips for Best Results

### Image Quality

✅ **Good:**
- 1080p or higher
- Clear, well-lit
- Horizontal text
- High contrast

❌ **Bad:**
- Blurry
- Shadows
- Rotated
- Low resolution

### Input Type Selection

| Content Type | Setting |
|--------------|---------|
| Printed textbook | `handwritten=False` |
| Handwritten notes | `handwritten=True` |
| Mixed | Try both, compare |
| Scanned (poor quality) | `handwritten=False` + manual review |

### Batch Processing

For large batches:
1. Process in groups of 10-20 images
2. Check quality on first few
3. Adjust settings if needed
4. Process remaining images
5. Merge all results

### Quality Thresholds

- **>90% confidence**: Excellent, use as-is
- **80-90% confidence**: Good, spot check
- **70-80% confidence**: Review recommended
- **<70% confidence**: Manual review required

## 🎓 Advanced Usage

### Custom Preprocessing

```python
# Access OCR engine directly for more control
ocr_engine = MathOCREngine(device='cuda')

# Custom preprocessing
from pathlib import Path
preprocessor = ImagePreprocessor()

# Try different settings
processed = preprocessor.preprocess(
    'input.png',
    enhance_contrast=True,
    denoise=True,
    adaptive_threshold=True  # Try False for handwritten
)

# Process with custom preprocessed image
result = ocr_engine.process_image(
    processed,
    preprocess=False  # Already preprocessed
)
```

### Export Block Data

```python
import json

# Export all block data
block_data = [{
    'type': block.block_type,
    'content': block.content,
    'confidence': block.confidence,
    'bbox': block.bbox
} for block in result.blocks]

with open('./output/blocks.json', 'w') as f:
    json.dump(block_data, f, indent=2)

files.download('./output/blocks.json')
```

### Filter by Confidence

```python
# Get only high-confidence blocks
high_conf = [b for b in result.blocks if b.confidence > 0.85]

# Regenerate LaTeX from filtered blocks
filtered_latex = ' '.join([
    f"${b.content}$" if b.block_type == 'inline_math'
    else f"\n$$\n{b.content}\n$$\n" if b.block_type == 'display_math'
    else b.content
    for b in high_conf
])

print(filtered_latex)
```

## 💡 Pro Tips

1. **Test First**: Process 1-2 pages first to check quality
2. **GPU Required**: Much faster than CPU (5-10x)
3. **Check Confidence**: Always review low-confidence blocks
4. **Save Preprocessed**: Keep preprocessed images for debugging
5. **Batch Smart**: Process similar content together
6. **Version Control**: Save original images and outputs

## 🆘 Need Help?

1. Check confidence scores: `analyze_quality(result)`
2. Review validation errors: `result.validation_errors`
3. Inspect blocks: `for block in result.blocks: print(block)`
4. Try different settings: handwritten mode, preprocessing options
5. Check preprocessed image: View `result.preprocessed_image_path`

## ✅ Checklist

Before processing a large batch:

- [ ] GPU runtime enabled
- [ ] Test on 1-2 images first
- [ ] Check quality metrics
- [ ] Adjust settings if needed
- [ ] Ready to batch process

---

**Ready to go?** Upload your first image and start processing! 🚀

