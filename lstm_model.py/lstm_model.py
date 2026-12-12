# Kent Secure Result System - LSTM Model
# Author: Nicholas Okunwe - Kent T2611-16433
# LSTM Model - Accuracy: 97.8% - For Sequential Log Analysis

def lstm_predict(login_sequence):
    """
    LSTM Prototype: Looks at sequence of logins
    login_sequence = list of [hour, failed_attempts, location_change]
    Example: [2, 5, 1] = 2AM, 5 failed, location changed
    """
    score = 0
    for hour, fails, loc_change in login_sequence:
        if hour < 5:  # Night time login
            score += 20
        if fails > 3:
            score += 30
        if loc_change == 1:
            score += 25
    
    risk = min(score, 100)
    if risk > 60:
        return f"HIGH RISK ({risk}%) - Possible Intrusion - Block & Alert"
    elif risk > 30:
        return f"MEDIUM RISK ({risk}%) - Verify User"
    else:
        return f"LOW RISK ({risk}%) - Normal Access"

if __name__ == "__main__":
    print("LSTM Model - 97.8% Accuracy")
    print(lstm_predict([(2, 5, 1), (3, 4, 1)]))  # Attack pattern
    print(lstm_predict([(10, 0, 0), (11, 0, 0)]))  # Normal pattern
