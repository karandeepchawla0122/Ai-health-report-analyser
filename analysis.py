def analyze_health(hemoglobin, total_cholesterol, ldl, hdl, blood_sugar, blood_pressure, gender):
    results = []

    gender = gender.lower().strip()

    # -------- Input Validation --------
    if gender not in ["male", "female"]:
        return [{
            "title": "Invalid Gender",
            "status": "Error",
            "message": "Gender must be Male or Female.",
            "precautions": [
                "Please select a valid gender.",
                "Check the input and try again."
            ]
        }]

    invalid_fields = []

    if hemoglobin <= 0:
        invalid_fields.append("Hemoglobin")
    if total_cholesterol <= 0:
        invalid_fields.append("Total Cholesterol")
    if ldl <= 0:
        invalid_fields.append("LDL Cholesterol")
    if hdl <= 0:
        invalid_fields.append("HDL Cholesterol")
    if blood_sugar <= 0:
        invalid_fields.append("Blood Sugar")
    if blood_pressure <= 0:
        invalid_fields.append("Systolic Blood Pressure")

    if invalid_fields:
        return [{
            "title": "Invalid Input",
            "status": "Error",
            "message": f"These values cannot be 0 or negative: {', '.join(invalid_fields)}.",
            "precautions": [
                "Please enter valid medical values.",
                "Check the report and try again."
            ]
        }]

    # -------- Hemoglobin --------
    low_hb = 13.0 if gender == "male" else 12.0

    if hemoglobin < low_hb:
        results.append({
            "title": "Hemoglobin",
            "status": "Low",
            "message": "Hemoglobin is low. This may indicate anemia or low iron level.",
            "precautions": [
                "Eat iron-rich foods like spinach, beans, and dates.",
                "Consult a doctor if you feel weakness or dizziness."
            ]
        })
    else:
        results.append({
            "title": "Hemoglobin",
            "status": "Normal",
            "message": "Hemoglobin is in the healthy range.",
            "precautions": [
                "Maintain a balanced diet.",
                "Continue regular health checkups."
            ]
        })

    # -------- Total Cholesterol --------
    if total_cholesterol < 200:
        results.append({
            "title": "Total Cholesterol",
            "status": "Normal",
            "message": "Total cholesterol is within the healthy range.",
            "precautions": [
                "Continue a healthy diet.",
                "Exercise regularly."
            ]
        })
    elif total_cholesterol <= 239:
        results.append({
            "title": "Total Cholesterol",
            "status": "Borderline",
            "message": "Total cholesterol is slightly above the healthy range.",
            "precautions": [
                "Reduce oily and fried foods.",
                "Exercise regularly and recheck your levels."
            ]
        })
    else:
        results.append({
            "title": "Total Cholesterol",
            "status": "High",
            "message": "Total cholesterol is high and may increase heart risk.",
            "precautions": [
                "Avoid fried and oily food.",
                "Do regular exercise and monitor cholesterol."
            ]
        })

    # -------- LDL --------
    if ldl < 100:
        results.append({
            "title": "LDL Cholesterol",
            "status": "Normal",
            "message": "LDL is in a healthy range.",
            "precautions": [
                "Maintain your healthy lifestyle.",
                "Continue eating low-fat foods."
            ]
        })
    elif ldl <= 129:
        results.append({
            "title": "LDL Cholesterol",
            "status": "Borderline",
            "message": "LDL is slightly above optimal.",
            "precautions": [
                "Be cautious with junk food and saturated fats.",
                "Stay physically active."
            ]
        })
    else:
        results.append({
            "title": "LDL Cholesterol",
            "status": "High",
            "message": "LDL is high and may increase heart disease risk.",
            "precautions": [
                "Reduce fried food, butter, and processed snacks.",
                "Consult a doctor if levels stay high."
            ]
        })

    # -------- HDL --------
    low_hdl = 40 if gender == "male" else 50

    if hdl >= 60:
        results.append({
            "title": "HDL Cholesterol",
            "status": "Normal",
            "message": "HDL is at a protective level.",
            "precautions": [
                "Keep following a healthy lifestyle.",
                "Continue regular physical activity."
            ]
        })
    elif hdl < low_hdl:
        results.append({
            "title": "HDL Cholesterol",
            "status": "Low",
            "message": "HDL is low and may increase heart disease risk.",
            "precautions": [
                "Exercise regularly and avoid smoking.",
                "Include healthy fats like nuts and fish in your diet."
            ]
        })
    else:
        results.append({
            "title": "HDL Cholesterol",
            "status": "Borderline",
            "message": "HDL is acceptable but can be improved.",
            "precautions": [
                "Stay active daily.",
                "Eat healthier fats instead of junk food."
            ]
        })

    # -------- Blood Sugar --------
    if blood_sugar < 70:
        results.append({
            "title": "Blood Sugar",
            "status": "Low",
            "message": "Blood sugar is lower than the healthy range.",
            "precautions": [
                "Do not skip meals and eat on time.",
                "Consult a doctor if you feel weakness, sweating, or dizziness."
            ]
        })
    elif blood_sugar <= 140:
        results.append({
            "title": "Blood Sugar",
            "status": "Normal",
            "message": "Blood sugar is in the healthy range.",
            "precautions": [
                "Maintain a healthy diet.",
                "Stay physically active."
            ]
        })
    else:
        results.append({
            "title": "Blood Sugar",
            "status": "High",
            "message": "Blood sugar is high and may indicate diabetes risk.",
            "precautions": [
                "Reduce sugary foods and soft drinks.",
                "Monitor sugar regularly and consult a doctor if needed."
            ]
        })

    # -------- Systolic Blood Pressure --------
    if blood_pressure < 90:
        results.append({
            "title": "Systolic Blood Pressure",
            "status": "Low",
            "message": "Systolic blood pressure is low.",
            "precautions": [
                "Drink enough fluids and avoid standing up suddenly if feeling dizzy.",
                "Consult a doctor if low BP happens frequently."
            ]
        })
    elif blood_pressure <= 120:
        results.append({
            "title": "Systolic Blood Pressure",
            "status": "Normal",
            "message": "Systolic blood pressure is in the healthy range.",
            "precautions": [
                "Continue a balanced lifestyle.",
                "Monitor blood pressure regularly."
            ]
        })
    elif blood_pressure <= 139:
        results.append({
            "title": "Systolic Blood Pressure",
            "status": "Borderline",
            "message": "Systolic blood pressure is slightly elevated.",
            "precautions": [
                "Reduce salt intake and manage stress.",
                "Track blood pressure regularly."
            ]
        })
    else:
        results.append({
            "title": "Systolic Blood Pressure",
            "status": "High",
            "message": "Systolic blood pressure is high and needs attention.",
            "precautions": [
                "Reduce salt, oily food, and stress.",
                "Consult a doctor if readings stay high."
            ]
        })

    return results