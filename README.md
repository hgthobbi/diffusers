# AI Image Generation with Diffusers

This project uses the Hugging Face Diffusers library to generate AI images using Stable Diffusion models.

## Features

- Generate high-quality AI images from text prompts
- Support for various Stable Diffusion models
- Optimized for macOS with MPS acceleration
- Memory-efficient attention slicing for lower RAM usage

## Prerequisites

- macOS with Apple Silicon (M1/M2/M3) or Intel chip
- Python 3.8 or higher
- At least 8GB RAM (16GB+ recommended)

## Installation

### 1. Clone or navigate to the project directory
```bash
cd /path/to/your/project
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
```

### 3. Activate the virtual environment
```bash
source venv/bin/activate
```

### 4. Install required dependencies
```bash
pip install diffusers torch torchvision torchaudio accelerate transformers
```

## Usage

### Basic Image Generation

1. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

2. **Run the image generation script:**
   ```bash
   python imageGenerate.py
   ```

3. **The generated image will be saved as `generated_image.png` in the project directory.**

### Customizing Prompts

Edit the `prompt` variable in `imageGenerate.py` to generate different images:

```python
prompt = "your custom text description here"
```

### Example Prompts

- `"a photorealistic image of a cat sitting on a mountain peak at sunset"`
- `"a futuristic cityscape with flying cars and neon lights"`
- `"a serene forest with a magical glowing tree in the center"`

## Configuration

### Model Selection

The script currently uses the FLUX.1-Krea-dev model. You can change this by modifying:

```python
pipe = DiffusionPipeline.from_pretrained("model-name-here")
```

### Device Configuration

- **MPS (Apple Silicon):** `pipe.to("mps")` - Fastest on M1/M2/M3 Macs
- **CPU:** `pipe.to("cpu")` - Slower but works on all systems
- **CUDA:** `pipe.to("cuda")` - For NVIDIA GPUs (not available on Mac)

### Memory Optimization

For systems with less than 64GB RAM:
```python
pipe.enable_attention_slicing()
```

## File Structure

```
diffusers/
├── README.md
├── imageGenerate.py
├── venv/                    # Virtual environment
└── generated_image.png      # Generated image (after running)
```

## Troubleshooting

### Common Issues

1. **"No module named 'diffusers'"**
   - Make sure the virtual environment is activated
   - Run: `source venv/bin/activate`

2. **"ModuleNotFoundError: No module named 'torch'"**
   - Install PyTorch: `pip install torch torchvision torchaudio`

3. **"StableDiffusionPipeline requires the transformers library"**
   - Install transformers: `pip install transformers`

4. **Memory errors**
   - Enable attention slicing: `pipe.enable_attention_slicing()`
   - Close other applications to free up RAM

### Performance Tips

- Use MPS acceleration on Apple Silicon Macs for best performance
- Keep the virtual environment activated while working
- Generate images during low system usage periods

## Dependencies

- **diffusers**: Core image generation library
- **torch**: PyTorch deep learning framework
- **transformers**: Hugging Face transformers library
- **accelerate**: Hugging Face acceleration library
- **Pillow**: Image processing library

## License

This project uses open-source libraries. Please check individual library licenses for more details.

## Contributing

Feel free to modify the prompts, try different models, or add new features!

## Resources

- [Diffusers Documentation](https://huggingface.co/docs/diffusers/)
- [Stable Diffusion Models](https://huggingface.co/models?pipeline_tag=text-to-image)
- [PyTorch Installation Guide](https://pytorch.org/get-started/locally/)
