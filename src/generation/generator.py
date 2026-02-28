import os
import base64
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

USE_OPENAI = bool(os.getenv("OPENAI_API_KEY"))

try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except Exception:
    client = None


def encode_image(image_path: str) -> str:
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode("utf-8")


def mock_answer(query: str, contexts: List[Dict]) -> Dict:
    """
    Free fallback generator (no API).
    Creates grounded answer from retrieved context.
    """

    text_parts = []
    image_pages = []

    for c in contexts:
        if c["type"] in ["text", "text_from_image"]:
            text_parts.append(c["content"][:200])

        if c["type"] == "image":
            image_pages.append(c["page"])

    answer = "Based on the retrieved document context:\n\n"

    if text_parts:
        answer += "Text evidence:\n" + " ".join(text_parts[:2]) + "\n\n"

    if image_pages:
        answer += f"Relevant visual content found on page(s): {set(image_pages)}.\n"

    answer += "This answer is generated without external API (mock mode)."

    sources = [
        {
            "document_id": c.get("source"),
            "page_number": c.get("page"),
            "content_type": c.get("type")
        }
        for c in contexts
    ]

    return {"answer": answer, "sources": sources}


def generate_answer(query: str, contexts: List[Dict]) -> Dict:
    """
    Use OpenAI if available, otherwise fallback to mock generator.
    """

    if not USE_OPENAI or client is None:
        return mock_answer(query, contexts)

    try:
        text_context = ""
        sources = []

        for c in contexts:
            sources.append({
                "document_id": c.get("source"),
                "page_number": c.get("page"),
                "content_type": c.get("type")
            })

            if c.get("type") in ["text", "text_from_image"]:
                text_context += c.get("content", "")[:500] + "\n"

        response = client.responses.create(
            model="gpt-4o-mini",
            input=f"Answer the question using this context:\n\n{text_context}\n\nQuestion: {query}",
            max_output_tokens=200
        )

        answer_text = response.output_text

        return {"answer": answer_text, "sources": sources}

    except Exception:
        # Fallback if quota error
        return mock_answer(query, contexts)