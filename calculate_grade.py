def calculate_grade(score):
    if not isinstance(score, (int, float)):
        raise TypeError("Score needs to be int or float")
    
    if score < 0 or score > 100:
        raise ValueError("Score needs to be between 0 and 100")
    
    #Get letter grade

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    