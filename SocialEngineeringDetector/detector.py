"""
Core Engine of the Social Engineering Detector.
Orchestrates preprocessing, fact extraction, and rule evaluation.
"""
from preprocessing import preprocess_text
from utils import extract_facts
from rules import evaluate_rules

# Adjusted weights to reduce false positives.
# Base facts have lower scores; combined inferred facts have higher scores.
WEIGHTS = {
    # Base facts
    "Link": 10,
    "Email Included": 5,
    "OTP Requested": 40,
    "Password Requested": 40,
    "Urgency": 10,
    "Fear": 10,
    "Authority": 10,
    "Reward": 10,
    "Threat": 15,
    "Credential": 15,
    "Action": 5,
    
    # Inferred facts (Rules add bonus scores when contexts combine)
    "High Risk Indicator": 25,
    "Possible Phishing": 25,
    "Possible Baiting": 20,
    "Fear Manipulation": 25,
    "Credential Theft": 30,
    "Authority Scam": 25,
    "Compounding Risk": 20,
}

def calculate_risk_score(facts: set) -> int:
    """
    Calculates a weighted risk score based on the extracted facts.
    Normalizes the score to 0-100.
    """
    score = 0
    for fact in facts:
        score += WEIGHTS.get(fact, 0)
    
    # Cap score at 100
    return min(score, 100)

def get_risk_level(score: int) -> str:
    """Returns the risk level category based on the score."""
    if score <= 30:
        return "Safe"
    elif score <= 55:
        return "Suspicious"
    elif score <= 75:
        return "High Risk"
    else:
        return "Very High Risk"

def determine_attack_type(inferred_facts: set) -> str:
    """
    Determines the primary attack type from inferred facts.
    """
    if "Credential Theft" in inferred_facts:
        return "Credential Theft"
    elif "Possible Phishing" in inferred_facts:
        return "Phishing"
    elif "Authority Scam" in inferred_facts:
        return "Authority Impersonation"
    elif "Fear Manipulation" in inferred_facts:
        return "Extortion / Fear Manipulation"
    elif "Possible Baiting" in inferred_facts:
        return "Baiting / Reward Scam"
    elif "Compounding Risk" in inferred_facts or "High Risk Indicator" in inferred_facts:
        return "Generic Social Engineering"
    else:
        return "None Detected"

def generate_recommendations(facts: set, attack_type: str) -> list:
    """
    Generates actionable recommendations based on findings.
    """
    recs = []
    if "Link" in facts:
        recs.append("Do not click unknown links. Verify through official sources.")
    if "OTP Requested" in facts or "Password Requested" in facts or "Credential" in facts:
        recs.append("Never share your password, OTP, or sensitive personal information.")
    if "Urgency" in facts or "Threat" in facts:
        recs.append("Take a moment to pause. Scammers use urgency to force quick, irrational decisions.")
    if "Authority" in facts:
        recs.append("Verify the sender's identity. Legitimate authorities rarely make urgent threats over messages.")
    if "Reward" in facts:
        recs.append("Remember: If it looks too good to be true, it probably is.")
        
    if not recs:
        recs.append("The message appears safe, but always remain vigilant.")
        
    return recs

def analyze_message(text: str) -> dict:
    """
    Main entry point for analyzing a message.
    Implements the Forward Chaining inference process.
    """
    if not text.strip():
         return {
            "prediction": "NO INPUT",
            "score": 0,
            "risk_level": "Safe",
            "attack_type": "None",
            "detected_indicators": [],
            "triggered_rules": [],
            "recommendations": [],
            "preprocessed_info": {"normalized": "", "tokens": [], "has_url": False, "has_email": False}
        }

    # Step 1: Preprocessing
    preprocessed = preprocess_text(text)
    
    # Step 2 & 3: Knowledge Base & Fact Extraction
    base_facts = extract_facts(preprocessed)
    
    # Step 4 & 5: Rule Engine & Forward Chaining
    all_facts = set(base_facts)
    all_triggered_rules = []
    
    iteration = 0
    max_iterations = 10
    while iteration < max_iterations:
        triggered_rules, inferred_facts = evaluate_rules(all_facts)
        
        new_facts = inferred_facts - all_facts
        new_rules = [r for r in triggered_rules if r not in all_triggered_rules]
        
        if not new_facts and not new_rules:
            break # Reached a stable state, forward chaining complete
            
        all_facts.update(new_facts)
        all_triggered_rules.extend(new_rules)
        iteration += 1

    # Step 6: Risk Calculation
    score = calculate_risk_score(all_facts)
    risk_level = get_risk_level(score)
    
    # Step 7: Attack Classification
    attack_type = determine_attack_type(all_facts)
    
    # Determine overall prediction
    if score > 55:
        prediction = "SOCIAL ENGINEERING DETECTED"
    elif score > 30:
        prediction = "POTENTIAL RISK"
    else:
        prediction = "LIKELY SAFE"
    
    # Step 8 & 9: Explanation & Recommendations
    recommendations = generate_recommendations(all_facts, attack_type)
    
    return {
        "prediction": prediction,
        "score": score,
        "risk_level": risk_level,
        "attack_type": attack_type,
        "detected_indicators": sorted(list(base_facts)),
        "triggered_rules": all_triggered_rules,
        "recommendations": recommendations,
        "preprocessed_info": preprocessed
    }
