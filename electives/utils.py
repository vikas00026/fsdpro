def calculate_final_score(test_score, cgpa):
    return (test_score * 10) + (cgpa * 10)


def check_eligibility(final_score, difficulty):
    return final_score >= (difficulty * 10)