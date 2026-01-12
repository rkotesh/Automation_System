def classify_document(text):
    """
    Categorizes the document based on keywords found in the text.
    Returns the category name (HR, Finance, Operations, Legal, or Unknown).
    """
    text = text.lower()
    
    categories = {
        "HR": ["resume", "interview", "hiring", "salary", "onboarding", "candidate", "human resources"],
        "Finance": ["invoice", "payment", "tax", "budget", "billing", "financial", "cost"],
        "Operations": ["logistics", "supply", "shipping", "inventory", "schedule", "warehouse", "delivery"],
        "Legal": ["contract", "agreement", "nda", "terms", "compliance", "lawsuit", "legal"]
    }

    # Count matches for each category
    scores = {category: 0 for category in categories}
    
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in text:
                scores[category] += text.count(keyword)

    # Determine category with highest score
    if not any(scores.values()):
        return "Unknown"
        
    best_category = max(scores, key=scores.get)
    
    # If there's a tie or very low confidence, we could handle it, 
    # but for now we just take the max.
    return best_category
