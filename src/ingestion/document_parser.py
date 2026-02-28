import fitz  # PyMuPDF
import os
from PIL import Image
import io
from typing import List, Dict
from src.ingestion.image_processor import ocr_image

IMAGE_OUTPUT_DIR = "data/images"
os.makedirs(IMAGE_OUTPUT_DIR, exist_ok=True)


def parse_pdf(file_path: str) -> List[Dict]:
    """
    Extract text, images, and OCR text from images in a PDF.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    doc = fitz.open(file_path)
    chunks = []

    for page_index in range(len(doc)):
        page = doc[page_index]
        page_number = page_index + 1

        # -------- TEXT EXTRACTION --------
        text = page.get_text("text").strip()
        if text:
            chunks.append({
                "content": text,
                "type": "text",
                "page": page_number,
                "source": os.path.basename(file_path)
            })

        # -------- IMAGE EXTRACTION --------
        image_list = page.get_images(full=True)

        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)

            image_bytes = base_image["image"]
            image_ext = base_image["ext"]

            image_filename = (
                f"{os.path.basename(file_path).replace('.pdf','')}"
                f"_page{page_number}_img{img_index}.{image_ext}"
            )

            image_path = os.path.join(IMAGE_OUTPUT_DIR, image_filename)

            # Save image
            image = Image.open(io.BytesIO(image_bytes))
            image.save(image_path)

            # ---- IMAGE CHUNK ----
            chunks.append({
                "content": image_path,
                "type": "image",
                "page": page_number,
                "source": os.path.basename(file_path)
            })

            # ---- OCR TEXT FROM IMAGE ----
            ocr_result = ocr_image(image_path)

            if ocr_result["content"]:
                chunks.append({
                    "content": ocr_result["content"],
                    "type": "text_from_image",
                    "page": page_number,
                    "source": os.path.basename(file_path),
                    "image_path": image_path
                })

    doc.close()
    return chunks