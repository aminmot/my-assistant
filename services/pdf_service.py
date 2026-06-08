"""PDF text extraction service."""
import logging

logger = logging.getLogger(__name__)


def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF file.

    Args:
        file_path: Path to the PDF file.

    Returns:
        Extracted text content.

    Raises:
        ImportError: If PyMuPDF is not installed.
        FileNotFoundError: If the file does not exist.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise ImportError(
            "PyMuPDF is not installed. Install it with: pip install PyMuPDF"
        )

    doc = fitz.open(file_path)
    text_parts = []

    for page in doc:
        text = page.get_text()
        text_parts.append(text)

    doc.close()
    return ''.join(text_parts)