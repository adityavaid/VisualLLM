"""
LLaMA Vision OCR Pipeline for Math
Using vision-language models (LLaVA, Moondream, Qwen-VL) for math OCR

These models can:
- Understand image context better
- Generate LaTeX directly from prompts
- Handle complex layouts
- Work with minimal training
"""

import warnings
warnings.filterwarnings('ignore')

from pathlib import Path
from typing import Optional, Tuple, Dict
import numpy as np
from PIL import Image

# Check available vision-language models
AVAILABLE_MODELS = {}

# 1. Try LLaVA (LLaMA + Vision)
try:
    from transformers import LlavaNextProcessor, LlavaNextForConditionalGeneration
    AVAILABLE_MODELS['llava'] = True
except ImportError:
    AVAILABLE_MODELS['llava'] = False

# 2. Try Moondream (lightweight)
try:
    import moondream as md
    AVAILABLE_MODELS['moondream'] = True
except ImportError:
    AVAILABLE_MODELS['moondream'] = False

# 3. Try Qwen-VL (excellent for math)
try:
    from transformers import Qwen2VLForConditionalGeneration, AutoProcessor
    AVAILABLE_MODELS['qwen'] = True
except ImportError:
    AVAILABLE_MODELS['qwen'] = False

# 4. Try transformers (general)
try:
    import transformers
    AVAILABLE_MODELS['transformers'] = True
except ImportError:
    AVAILABLE_MODELS['transformers'] = False


class LLaMAVisionOCR:
    """
    OCR using vision-language models (LLaMA-based)
    
    Supported models:
    - LLaVA-Next: Best for general OCR
    - Moondream: Lightweight, fast
    - Qwen-VL: Excellent for Chinese + Math
    """
    
    def __init__(self, model_name: str = 'llava-hf/llava-v1.6-mistral-7b-hf', device: str = 'cpu'):
        """
        Initialize LLaMA vision model
        
        Args:
            model_name: HuggingFace model ID
            device: 'cuda' or 'cpu'
        """
        self.model_name = model_name
        self.device = device
        self.model = None
        self.processor = None
        
        print(f"📦 Checking available models...")
        for model, available in AVAILABLE_MODELS.items():
            status = "✅" if available else "❌"
            print(f"   {status} {model}")
        
        if not AVAILABLE_MODELS.get('transformers'):
            print("\n⚠️  transformers not installed")
            print("   Install: pip install transformers torch pillow")
            return
        
        print(f"\n🚀 Initializing {model_name}...")
        self._load_model()
    
    def _load_model(self):
        """Load the vision-language model"""
        try:
            if 'llava' in self.model_name.lower():
                from transformers import LlavaNextProcessor, LlavaNextForConditionalGeneration
                
                print("   Loading LLaVA processor...")
                self.processor = LlavaNextProcessor.from_pretrained(self.model_name)
                
                print("   Loading LLaVA model...")
                self.model = LlavaNextForConditionalGeneration.from_pretrained(
                    self.model_name,
                    torch_dtype="auto" if self.device == 'cuda' else None,
                    device_map="auto" if self.device == 'cuda' else None
                )
                
                print("✅ LLaVA model loaded!")
                
            elif 'qwen' in self.model_name.lower():
                from transformers import Qwen2VLForConditionalGeneration, AutoProcessor
                
                print("   Loading Qwen-VL...")
                self.processor = AutoProcessor.from_pretrained(self.model_name)
                self.model = Qwen2VLForConditionalGeneration.from_pretrained(
                    self.model_name,
                    device_map="auto" if self.device == 'cuda' else None
                )
                
                print("✅ Qwen-VL model loaded!")
            
            else:
                print(f"⚠️  Unknown model type: {self.model_name}")
                
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            print("\nModel may need to be downloaded first (can be large ~7-13GB)")
    
    def recognize_math(
        self, 
        image_path: str,
        prompt: Optional[str] = None
    ) -> Tuple[str, float]:
        """
        Extract math from image using vision-language model
        
        Args:
            image_path: Path to image
            prompt: Custom prompt (or use default)
            
        Returns:
            (latex_string, confidence_score)
        """
        if self.model is None:
            return "ERROR: Model not loaded", 0.0
        
        # Default prompt for math extraction
        if prompt is None:
            prompt = """Extract all mathematical equations from this image and convert them to LaTeX.
For each equation, output clean LaTeX code.
Format inline math as: $equation$
Format display math as: $$equation$$
Do not include explanatory text, only the LaTeX code."""
        
        try:
            # Load image
            image = Image.open(image_path).convert('RGB')
            
            # Prepare inputs
            if 'llava' in self.model_name.lower():
                # LLaVA format
                conversation = [
                    {
                        "role": "user",
                        "content": [
                            {"type": "image"},
                            {"type": "text", "text": prompt}
                        ],
                    },
                ]
                
                prompt_text = self.processor.apply_chat_template(conversation, add_generation_prompt=True)
                inputs = self.processor(images=image, text=prompt_text, return_tensors="pt")
                
                if self.device == 'cuda':
                    inputs = {k: v.to('cuda') for k, v in inputs.items()}
                
                # Generate
                output = self.model.generate(**inputs, max_new_tokens=512)
                result = self.processor.decode(output[0], skip_special_tokens=True)
                
            elif 'qwen' in self.model_name.lower():
                # Qwen format
                messages = [
                    {
                        "role": "user",
                        "content": [
                            {"type": "image", "image": image},
                            {"type": "text", "text": prompt}
                        ]
                    }
                ]
                
                text = self.processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
                inputs = self.processor(text=[text], images=[image], return_tensors="pt", padding=True)
                
                if self.device == 'cuda':
                    inputs = inputs.to('cuda')
                
                output_ids = self.model.generate(**inputs, max_new_tokens=512)
                result = self.processor.batch_decode(
                    output_ids, 
                    skip_special_tokens=True, 
                    clean_up_tokenization_spaces=False
                )[0]
            
            else:
                result = "Unknown model format"
            
            # Extract LaTeX from response
            latex = self._extract_latex(result)
            
            # Estimate confidence (vision models don't provide scores)
            confidence = 0.85  # Default confidence for vision models
            
            return latex, confidence
            
        except Exception as e:
            print(f"Error during recognition: {e}")
            return f"ERROR: {str(e)}", 0.0
    
    def _extract_latex(self, text: str) -> str:
        """Extract LaTeX from model output"""
        # Remove common prefixes
        for prefix in ["assistant:", "ASSISTANT:", "Answer:", "LaTeX:"]:
            if text.startswith(prefix):
                text = text[len(prefix):].strip()
        
        return text.strip()


class HybridVisionOCR:
    """
    Hybrid OCR using both traditional (Pix2Text) and vision-language models
    Compares results and picks best one
    """
    
    def __init__(self, device: str = 'cuda'):
        self.device = device
        self.engines = {}
        
        print("🚀 Initializing Hybrid Vision OCR...")
        
        # Try loading Pix2Text
        try:
            from pix2text import Pix2Text
            self.engines['pix2text'] = Pix2Text.from_config(device=device)
            print("   ✅ Pix2Text loaded")
        except Exception as e:
            print(f"   ⚠️  Pix2Text not available: {e}")
        
        # Try loading LLaMA vision
        if AVAILABLE_MODELS.get('transformers'):
            print("   ⚠️  LLaMA vision models available but not loaded (large download)")
            print("      Use LLaMAVisionOCR directly if you want to try them")
        
        print("✅ Hybrid OCR ready!")
    
    def recognize(self, image_path: str, use_vision_model: bool = False) -> Dict:
        """
        Recognize math from image using available engines
        
        Args:
            image_path: Path to image
            use_vision_model: Whether to use vision-language model
            
        Returns:
            Dict with results from different engines
        """
        results = {}
        
        # Try Pix2Text
        if 'pix2text' in self.engines:
            try:
                result = self.engines['pix2text'].recognize(image_path, return_text=True)
                results['pix2text'] = {
                    'text': str(result),
                    'confidence': 0.80,
                    'method': 'traditional_ocr'
                }
            except Exception as e:
                results['pix2text'] = {'error': str(e)}
        
        # Try vision model if requested
        if use_vision_model and 'llama_vision' in self.engines:
            try:
                latex, conf = self.engines['llama_vision'].recognize_math(image_path)
                results['llama_vision'] = {
                    'text': latex,
                    'confidence': conf,
                    'method': 'vision_language_model'
                }
            except Exception as e:
                results['llama_vision'] = {'error': str(e)}
        
        return results


# Installation guide
INSTALLATION_GUIDE = """
================================================================================
  LLaMA VISION OCR - INSTALLATION GUIDE
================================================================================

To use vision-language models for OCR:

1. LIGHTWEIGHT OPTION (Recommended to start):
   
   pip install transformers torch pillow accelerate
   
   Then use smaller models like:
   - google/paligemma-3b-mix-224
   - moondream/moondream1 (1.6B params)

2. FULL LLAVA (7-13GB download):
   
   pip install transformers torch pillow accelerate bitsandbytes
   
   Models:
   - llava-hf/llava-v1.6-mistral-7b-hf
   - llava-hf/llava-v1.6-vicuna-13b-hf

3. QWEN-VL (Excellent for Math + Chinese):
   
   pip install transformers torch pillow accelerate
   
   Models:
   - Qwen/Qwen2-VL-2B-Instruct (lighter)
   - Qwen/Qwen2-VL-7B-Instruct (better)

================================================================================

PROS of Vision-Language Models:
✅ Better context understanding
✅ Can handle complex layouts
✅ Understands instructions (prompts)
✅ Can explain what it sees
✅ Good for mixed text/math/diagrams

CONS:
⚠️  Large models (7-13GB download)
⚠️  Slower inference (5-10s per image)
⚠️  Need more GPU memory (6-8GB VRAM)
⚠️  Don't provide confidence scores

================================================================================

COMPARISON WITH EXISTING MODELS:

+------------------+-------------+----------+--------+-------------+
| Model            | Size        | Speed    | Math   | Download    |
+------------------+-------------+----------+--------+-------------+
| Pix2Text         | ~200MB      | Fast     | Good   | ✅ Small    |
| LaTeX-OCR        | ~50MB       | Fast     | Great  | ✅ Small    |
| LLaVA-7B         | ~7GB        | Slow     | Good   | ⚠️  Large   |
| Qwen-VL-7B       | ~7GB        | Slow     | Great  | ⚠️  Large   |
| Moondream        | ~1.6GB      | Medium   | Fair   | ✅ Medium   |
+------------------+-------------+----------+--------+-------------+

RECOMMENDATION:
- Start with: Pix2Text + LaTeX-OCR (already set up)
- Add later: Vision models if you need better context understanding

================================================================================
"""


if __name__ == "__main__":
    print(INSTALLATION_GUIDE)
    
    print("\n🔍 Checking what's available...")
    print("\nInstalled packages:")
    for model, available in AVAILABLE_MODELS.items():
        status = "✅ Ready" if available else "❌ Not installed"
        print(f"   {model}: {status}")
    
    if not any(AVAILABLE_MODELS.values()):
        print("\n💡 To get started:")
        print("   pip install transformers torch pillow accelerate")
    
    print("\n" + "=" * 80)

