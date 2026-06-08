"""NLP processing service for text analysis."""
import logging
import re
import string

logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """Clean and normalize text.

    Args:
        text: Raw text input.

    Returns:
        Cleaned text.
    """
    # Lowercase
    text = text.lower()

    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)

    # Remove special characters (keep alphanumeric and spaces)
    text = re.sub(r'[^a-z0-9\s]', '', text)

    return text.strip()


def extract_keywords_tfidf(text: str, top_n: int = 10) -> list:
    """Extract keywords using TF-IDF.

    Args:
        text: Cleaned text input.
        top_n: Number of top keywords to return.

    Returns:
        List of keyword tuples (word, score).
    """
    from collections import Counter

    # Simple word frequency as placeholder for TF-IDF
    # In production, use sklearn.feature_extraction.text.TfidfVectorizer
    words = text.split()

    # Common English stopwords
    stopwords = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at',
        'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were',
        'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does',
        'did', 'will', 'would', 'could', 'should', 'may', 'might',
        'can', 'shall', 'it', 'its', 'this', 'that', 'these', 'those',
        'i', 'you', 'he', 'she', 'we', 'they', 'me', 'him', 'her',
        'us', 'them', 'my', 'your', 'his', 'our', 'their',
    }

    filtered_words = [w for w in words if w not in stopwords and len(w) > 2]
    word_counts = Counter(filtered_words)

    return word_counts.most_common(top_n)


def analyze_sentiment(text: str) -> str:
    """Analyze sentiment of the text.

    Args:
        text: Input text.

    Returns:
        Sentiment label: 'positive', 'negative', or 'neutral'.
    """
    positive_words = {
        'good', 'great', 'excellent', 'best', 'better', 'nice',
        'amazing', 'wonderful', 'fantastic', 'perfect', 'love',
        'happy', 'joy', 'positive', 'success', 'successful',
    }

    negative_words = {
        'bad', 'terrible', 'awful', 'worst', 'poor', 'hate',
        'sad', 'angry', 'negative', 'fail', 'failed', 'failure',
        'disappointing', 'horrible', 'ugly', 'wrong', 'problem',
    }

    words = set(text.lower().split())

    pos_count = len(words & positive_words)
    neg_count = len(words & negative_words)

    if pos_count > neg_count:
        return 'positive'
    elif neg_count > pos_count:
        return 'negative'
    return 'neutral'


def extract_entities(text: str) -> list:
    """Extract named entities from text.

    This is a placeholder implementation. In production, use spaCy or NLTK.

    Args:
        text: Input text.

    Returns:
        List of entity dicts with 'text' and 'type' keys.
    """
    entities = []

    # Placeholder: extract capitalized words as potential entities
    # In production, use spaCy: nlp(text).ents
    words = text.split()
    for word in words:
        if word.istitle() and len(word) > 2:
            entities.append({'text': word, 'type': 'PERSON'})

    return entities