"""
Knowledge Base for the Social Engineering Detector.
Contains categories of words and phrases indicative of social engineering.
Refined to remove overly generic words and reduce false positives.
"""

KNOWLEDGE_BASE = {
    "urgency": {
        "urgent", "immediately", "asap", "action required", "act now", "limited time",
        "expires", "final notice", "deadline", "hurry", "warning",
        "before it's too late", "suspension", "suspend", "without delay"
    },
    "fear": {
        "breach", "compromised", "stolen", "unauthorized", "suspicious", 
        "blocked", "locked", "frozen", "penalty", "illegal", "warrant", "arrest",
        "fine", "tax", "jail", "hacked", "infected", "virus", "malware", "cancel", "canceled", "deletion"
    },
    "authority": {
        "admin", "administrator", "helpdesk", "police", "fbi", "irs",
        "government", "manager", "ceo", "director", "bank", "security", "officer",
        "attorney", "court", "official", "human resources", "it department", "sheriff", "microsoft security"
    },
    "credential": {
        "password", "passcode", "otp", "pin", "login", "log in", "sign in", "signin",
        "verify", "validation", "authenticate", "ssn", "social security", "credit card",
        "cvv", "account number", "credentials", "token", "identity"
    },
    "reward": {
        "won", "winner", "prize", "lottery", "cash", "money", "free", "gift",
        "reward", "bonus", "claim", "congratulations", "selected", "exclusive",
        "offer", "discount", "guaranteed", "sweepstakes", "giveaway"
    },
    "action": {
        "click", "download", "open", "reply", "visit", "go to", "follow",
        "pay", "wire", "transfer", "provide", "update", "confirm"
    },
    "threat": {
        "close", "terminate", "delete", "destroy", "legal action", "sue",
        "report", "arrest", "charges", "seize", "forfeit", "debt", "consequences"
    }
}
