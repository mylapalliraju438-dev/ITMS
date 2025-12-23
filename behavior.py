def analyze_driver_behavior(speed, signal_jump):
    rash_score = 0
    penalty = 0

    if speed > 80:
        rash_score += 5
        penalty += 1000

    if signal_jump == 1:
        rash_score += 10
        penalty += 2000

    return rash_score, penalty
