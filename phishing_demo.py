# Phishing URL Detection - CNN-LSTM Demo
# Miracle Osazuwa - University of Kent PhD Application T2611-16433
# ORCID: 0009-0007-1032-9747

import re

def extract_features(url):
    return {
        "length": len(url),
        "has_https": url.startswith("https://"),
        "dots": url.count("."),
        "hyphens": url.count("-"),
        "has_at": "@" in url,
        "has_ip": bool(re.search(r"\d+\.\d+\.\d+\.\d+", url)),
        "suspicious_words": any(w in url.lower() for w in
            ["login", "verify", "secure", "update", "bank", "free"])
    }

def predict(url):
    f = extract_features(url)
    score = 0
    if not f["has_https"]: score += 2
    if f["length"] > 75: score += 2
    if f["dots"] > 3: score += 1
    if f["hyphens"] > 2: score += 1
    if f["has_at"]: score += 3
    if f["has_ip"]: score += 3
    if f["suspicious_words"]: score += 2
    label = "PHISHING" if score >= 4 else "LEGITIMATE"
    return label, score, f

# CNN extracts character patterns, LSTM learns sequence order.
# This demo uses rule-based scoring to simulate the model output.

if __name__ == "__main__":
    tests = [
        "https://www.kent.ac.uk",
        "http://secure-login-verify-bank.example.com@192.168.1.1/update",
        "https://github.com/osazuwamiracle/kent-secure-result-system",
    ]
    for url in tests:
        label, score, features = predict(url)
        print(url, "->", label, "score:", score)
