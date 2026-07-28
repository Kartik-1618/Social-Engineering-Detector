"""
Text Preprocessing module for Basic NLP.
Handles lowercasing, whitespace normalization, tokenization,
and detecting indicators like URLs and email addresses.
"""
import re

def preprocess_text(text: str) -> dict:
    """
    Preprocess the text and extract basic tokens and structural indicators.
    Returns a dictionary of normalized text, tokens, and detected entities.
    """
    # Lowercase
    text_lower = text.lower()
    
    # Detect URLs
    url_pattern = re.compile(r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+|www\.[^\s]+')
    urls = url_pattern.findall(text_lower)
    has_url = len(urls) > 0
    
    # Detect emails
    email_pattern = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')
    emails = email_pattern.findall(text_lower)
    has_email = len(emails) > 0
    
    # Remove punctuation and normalize whitespace
    text_clean = re.sub(r'[^\w\s]', ' ', text_lower)
    text_clean = re.sub(r'\s+', ' ', text_clean).strip()
    
    # Tokenize words
    tokens = text_clean.split(' ')
    
    return {
        "original": text,
        "normalized": text_clean,
        "tokens": set(tokens),  # Set for fast lookup
        "has_url": has_url,
        "has_email": has_email,
        "urls": urls,
        "emails": emails
    }
