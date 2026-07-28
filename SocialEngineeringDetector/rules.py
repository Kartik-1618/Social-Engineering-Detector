"""
Rule Engine for the Expert System.
Defines logical inference rules for Forward Chaining.
"""

def evaluate_rules(facts: set) -> tuple:
    """
    Evaluates rules using Forward Chaining based on the current facts.
    Returns a list of triggered rule descriptions and a set of inferred new facts.
    """
    triggered_rules = []
    inferred_facts = set()
    
    # Rule 1: Urgency + Credential -> High Risk
    if "Urgency" in facts and "Credential" in facts:
        triggered_rules.append("Urgency + Credential Request -> High Risk Indicator")
        inferred_facts.add("High Risk Indicator")
        
    # Rule 2: Authority + Link -> Possible Phishing
    if "Authority" in facts and "Link" in facts:
        triggered_rules.append("Authority + Link -> Possible Phishing")
        inferred_facts.add("Possible Phishing")
        
    # Rule 3: Reward + Action -> Possible Baiting
    if "Reward" in facts and "Action" in facts:
        triggered_rules.append("Reward + Action -> Possible Baiting")
        inferred_facts.add("Possible Baiting")
        
    # Rule 4: Threat + Urgency -> Fear Manipulation
    if "Threat" in facts and "Urgency" in facts:
        triggered_rules.append("Threat + Urgency -> Fear Manipulation")
        inferred_facts.add("Fear Manipulation")
        
    # Rule 5: Authority + Fear -> Authority Scam
    if "Authority" in facts and "Fear" in facts:
        triggered_rules.append("Authority + Fear -> Authority Scam")
        inferred_facts.add("Authority Scam")
        
    # Rule 6: Threat + Link -> Malicious Link
    if "Threat" in facts and "Link" in facts:
        triggered_rules.append("Threat + Link -> High Risk Indicator")
        inferred_facts.add("High Risk Indicator")

    # Rule 7: Explicit Credential Theft
    if "OTP Requested" in facts or "Password Requested" in facts:
        triggered_rules.append("Password or OTP Requested -> Credential Theft")
        inferred_facts.add("Credential Theft")
        
    # Rule 8: Core Indicators Compounding
    core_suspicious = {"Urgency", "Fear", "Authority", "Credential", "Reward", "Threat", "OTP Requested", "Password Requested"}
    found_suspicious = facts.intersection(core_suspicious)
    if len(found_suspicious) >= 2:
        triggered_rules.append(f"Multiple core risk indicators ({len(found_suspicious)}) -> Compounding Risk")
        inferred_facts.add("Compounding Risk")
        
    return triggered_rules, inferred_facts
