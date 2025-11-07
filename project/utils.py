def calculate_score(survey_data):
    """
    Simple scoring system: 
    Convert answers into numeric points and sum.
    """

    
    score = 0
    # Example scoring logic
    risky_answers = ["Sometimes", "Often", "Always", "Yes"]

    for field, value in survey_data.items():
        if isinstance(value, str):
            if value in risky_answers:
                score += 2
        elif isinstance(value, list):  # activities
            score += len(value)

    return score
def calculate_score(cleaned_data):
    """
    Calculate total score based on survey responses.
    Adjust logic based on your form fields.
    """
    total = 0
    for key, value in cleaned_data.items():
        try:
            total += int(value)
        except (ValueError, TypeError):
            pass
    return total

