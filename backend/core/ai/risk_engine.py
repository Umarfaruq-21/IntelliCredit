import os
import pickle
import numpy as np

BASE_DIR = os.path.dirname(__file__)

model_path = os.path.join(BASE_DIR, "model.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)


def calculate_risk(text, notes=""):
    score = 0
    reasons = []

    text = text.lower()

    # 🔴 Risk factors
    if "loss" in text:
        score += 30
        reasons.append("Company is reporting losses")

    if "debt" in text:
        score += 20
        reasons.append("High debt detected")

    if "litigation" in text:
        score += 40
        reasons.append("Legal issues found")

    # 🟢 Positive factors
    if "profit" in text:
        score -= 10
        reasons.append("Company is profitable")

    if "growth" in text:
        score -= 10
        reasons.append("Positive growth observed")

    # 🧠 Notes (manual input)
    if "40%" in notes:
        score += 25
        reasons.append("Low production capacity")

    # =========================
    # 🤖 ML PART (NEW ADDITION)
    # =========================

    # Simple feature extraction (basic for now)
    income = 50000
    debt = 5000

    if "low income" in text:
        income = 20000
    if "high income" in text:
        income = 70000

    if "high debt" in text:
        debt = 9000
    if "low debt" in text:
        debt = 2000

    features = np.array([[income, debt]])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    ml_score = int(probability * 100)

    score += ml_score

    reasons.append(f"ML predicted risk probability: {round(probability, 2)}")

    # 🎯 Decision logic
    if score > 60:
        decision = "Reject"
        interest = None
        loan_limit = 0
    else:
        decision = "Approve"
        interest = round(10 + score / 10, 2)
        loan_limit = max(50000, 1000000 - score * 5000)

    return {
        "score": score,
        "ml_probability": float(probability),  # 🔥 AI output
        "decision": decision,
        "interest_rate": interest,
        "loan_limit": loan_limit,
        "reasons": reasons
    }