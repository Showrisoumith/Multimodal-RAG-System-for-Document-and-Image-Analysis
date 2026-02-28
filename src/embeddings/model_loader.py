from sentence_transformers import SentenceTransformer
from PIL import Image

# Load CLIP model once (global)
model = SentenceTransformer("clip-ViT-B-32")


def embed_text(text: str):
    """
    Generate embedding for text or OCR text.
    """
    return model.encode(text)


def embed_image(image_path: str):
    """
    Generate embedding for an image file.
    """
    image = Image.open(image_path)
    return model.encode(image)