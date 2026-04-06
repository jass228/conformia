"""
Module for performing OCR using Mistral API.
"""
import base64
from mistralai.client import Mistral
from config.settings import MISTRAL_API_KEY, MIME_TYPES, OCR_MODEL

def ocr_mistral(file_bytes: bytes, file_type: str) -> str:
    """Perform OCR on the given document bytes using Mistral API.

    Args:
        file_bytes (bytes): The bytes of the document to process.
        file_type (str): MIME type of the file

    Returns:
        str: The extracted text from the document.
    """
    if not MISTRAL_API_KEY:
        raise ValueError("MISTRAL_API_KEY is not set in environment variables.")

    client = Mistral(api_key=MISTRAL_API_KEY)

    # Encode the file bytes to base64
    base64_file = base64.b64encode(file_bytes).decode('utf-8')

    # Get MIME type
    mime_type = MIME_TYPES.get(file_type, 'application/pdf')

    # Call Mistral API for OCR
    ocr_response = client.ocr.process(
        model=OCR_MODEL,
        document={
            "type": "document_url",
            "document_url": f"data:{mime_type};base64,{base64_file}"
        },
        include_image_base64=False
    )

    # Combine markdown from all pages
    markdown_content = ""
    for page in ocr_response.pages:
        markdown_content += page.markdown + "\n\n"

    return markdown_content.strip()
