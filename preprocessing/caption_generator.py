from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import os

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

INPUT_DIR = "./processed"

def generate_captions():
    for file in os.listdir(INPUT_DIR):
        if file.endswith(".png"):
            path = os.path.join(INPUT_DIR, file)

            image = Image.open(path).convert('RGB')
            inputs = processor(image, return_tensors="pt")

            out = model.generate(**inputs)
            caption = processor.decode(out[0], skip_special_tokens=True)

            print(f"{file} → {caption}")

if __name__ == "__main__":
    generate_captions()