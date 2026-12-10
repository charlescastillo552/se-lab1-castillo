def average(grades):
    if not grades:
        raise ValueError("grades must not be empty")
    return sum(grades) / len(grades)