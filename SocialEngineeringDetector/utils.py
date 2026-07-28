"""
Utility functions for text analysis and fact extraction.
"""
from knowledge import KNOWLEDGE_BASE

def extract_facts(preprocessed_data: dict) -> set:
    """
    Extract basic facts from the preprocessed text based on the Knowledge Base.
    Uses substring matching for multi-word phrases and token matching for single words.
    """
    facts = set()
    normalized_text = preprocessed_data["normalized"]
    tokens = preprocessed_data["tokens"]
    
    # Check URLs and Emails
    if preprocessed_data["has_url"]:
        facts.add("Link")
    if preprocessed_data["has_email"]:
        facts.add("Email Included")
        
    # specific high-risk words
    if "otp" in tokens:
        facts.add("OTP Requested")
    if "password" in tokens or "passcode" in tokens:
        facts.add("Password Requested")

    # Evaluate against knowledge base categories
    for category, indicators in KNOWLEDGE_BASE.items():
        for indicator in indicators:
            if " " in indicator:
                # Multi-word check
                if indicator in normalized_text:
                    facts.add(category.capitalize())
            else:
                # Single word token check
                if indicator in tokens:
                    facts.add(category.capitalize())
                    
    return facts
