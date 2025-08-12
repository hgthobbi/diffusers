from diffusers import DiffusionPipeline

try:
    # Try SDXL first
    print("Attempting to load SDXL...")
    pipe = DiffusionPipeline.from_pretrained("stabilityai/stable-diffusion-xl-base-1.0")
    print("SDXL loaded successfully!")
except Exception as e:
    print(f"SDXL failed: {e}")
    print("Falling back to SD 1.5...")
    pipe = DiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5")
    print("SD 1.5 loaded successfully!")
pipe = pipe.to("mps")

# Recommended if your computer has < 64 GB of RAM
pipe.enable_attention_slicing()

prompt = "a photorealistic image where there is a golden retriever dog riding on a cow's back. The cow is jumping over the moon."
image = pipe(prompt).images[0]

# Save the image to disk
image.save("generated_image.png")