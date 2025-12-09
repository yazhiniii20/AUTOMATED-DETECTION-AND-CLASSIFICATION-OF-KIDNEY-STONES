def get_recommendations(diagnosis):
    recommendations = []
    if diagnosis == "Stone":
        recommendations = [
            "Increase fluid intake to at least 2-3 liters per day.",
            "Limit sodium and animal protein intake.",
            "Avoid oxalate-rich foods like spinach, nuts, and chocolate.",
            "Consult a urologist for further evaluation."
        ]
    elif diagnosis == "Cyst":
        recommendations = [
            "Most simple kidney cysts do not require treatment.",
            "Periodic ultrasound monitoring is recommended.",
            "Consult a nephrologist if you experience pain or fever."
        ]
    elif diagnosis == "Tumor":
        recommendations = [
            "Immediate consultation with an oncologist/urologist is required.",
            "Further imaging (CT/MRI) may be needed for staging.",
            "Do not ignore symptoms like blood in urine or flank pain."
        ]
    elif diagnosis == "Normal":
        recommendations = [
            "Maintain a healthy lifestyle with balanced diet and hydration.",
            "Regular check-ups are good practice."
        ]
    return recommendations
