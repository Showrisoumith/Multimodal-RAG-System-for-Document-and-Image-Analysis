import pytesseract
from PIL import Image
from typing import Dict


def ocr_image(image_path: str) -> Dict:
    """
    Perform OCR on an image and return extracted text with metadata.
    """

    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img).strip()

        return {
            "content": text,
            "type": "text_from_image",
            "image_path": image_path
        }

    except Exception as e:
        return {
            "content": "",
            "type": "text_from_image",
            "image_path": image_path,
            "error": str(e)
        }