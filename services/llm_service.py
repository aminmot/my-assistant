"""LLM integration service (placeholder for future implementation)."""
import logging

logger = logging.getLogger(__name__)


def ask_about_document(document_text: str, question: str) -> str:
    """Ask an LLM a question about a document.

    Args:
        document_text: Extracted text from the document.
        question: The question to ask.

    Returns:
        The LLM's response.

    Note:
        This is a placeholder. Implement with OpenAI or Ollama API.
    """
    logger.warning("LLM service not yet implemented")
    return "LLM integration is not yet implemented."