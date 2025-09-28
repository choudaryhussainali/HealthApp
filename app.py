import streamlit as st
from datetime import datetime

# Analyze health function
def analyze_health(patient):
    temperature = patient["temperature"]
    systolic = patient["systolic"]
    diastolic = patient["diastolic"]
    symptoms = patient["symptoms"]

    suggestions = []

    # Temperature check
    if temperature >= 38.0:
        suggestions.append("Possible fever")
    if temperature > 40.0:
        suggestions.append("⚠️ High fever, seek urgent medical care")

    # Symptoms check
    if "cough" in symptoms and "shortness of breath" in symptoms:
        suggestions.append("Possible respiratory issue")

    if "chest pain" in symptoms or "dizziness" in symptoms:
        suggestions.append("Consult doctor immediately")

    # Blood pressure checks
    if systolic < 90 or diastolic < 60:
        suggestions.append("Low blood pressure (Hypotension)")
    elif systolic > 140 or diastolic > 90:
        suggestions.append("High blood pressure (Hypertension)")
    else:
        suggestions.append("Blood pressure within normal range")

    # Critical emergency BP
    if systolic > 180 or diastolic > 120:
        suggestions.append("⚠️ Hypertensive crisis! Seek emergency care")
    if systolic < 70 or diastolic < 40:
        suggestions.append("⚠️ Severe hypotension! Seek emergency care")

    if not suggestions:
        suggestions.append("No urgent issues detected")

    return suggestions


# Streamlit UI
st.set_page_config(page_title="Patient Health Checker", page_icon="🩺", layout="centered")

st.title("🩺 Patient Health Checker")
st.write("Enter patient details below to generate a health report.")

# Predefined symptoms
predefined_symptoms = [
    "cough", "fever", "headache", "sore throat",
    "shortness of breath", "fatigue", "chest pain",
    "dizziness", "nausea", "body aches"
]

# Input form
with st.form("patient_form"):
    name = st.text_input("Patient's Name")

    temperature = st.number_input("Body Temperature (°C)", min_value=25.0, max_value=45.0, step=0.1)

    blood_pressure = st.text_input("Blood Pressure (e.g., 120/80)")

    symptoms = st.multiselect("Select Symptoms", options=predefined_symptoms)

    other_symptoms = st.text_area("Other Symptoms (optional)", help="Enter additional symptoms, comma separated")

    submitted = st.form_submit_button("Generate Report")

# Process inputs
if submitted:
    # Validate BP
    try:
        if "/" not in blood_pressure:
            st.error("❌ Please enter blood pressure in format systolic/diastolic (e.g., 120/80)")
        else:
            parts = blood_pressure.split("/")
            if len(parts) == 2 and all(p.strip().isdigit() for p in parts):
                systolic, diastolic = map(int, parts)

                # Combine predefined + additional symptoms
                symptom_list = [s.strip().lower() for s in symptoms]
                if other_symptoms:
                    symptom_list += [s.strip().lower() for s in other_symptoms.split(",") if s.strip()]

                # Build patient data
                patient = {
                    "name": name if name else "Unknown",
                    "temperature": temperature,
                    "blood_pressure": blood_pressure,
                    "systolic": systolic,
                    "diastolic": diastolic,
                    "symptoms": symptom_list
                }

                # Analyze health
                suggestions = analyze_health(patient)

                # Display report
                st.subheader("📋 Patient Health Report")
                st.write(f"**Name:** {patient['name']}")
                st.write(f"**Temperature:** {patient['temperature']}°C")
                st.write(f"**Blood Pressure:** {patient['blood_pressure']}")
                st.write(f"**Symptoms:** {', '.join(patient['symptoms']) if patient['symptoms'] else 'None'}")
                st.write(f"**Report Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

                st.subheader("💡 Suggestions")
                for suggestion in suggestions:
                    st.markdown(f"- {suggestion}")
            else:
                st.error("❌ Invalid blood pressure format. Use numbers like 120/80.")
    except Exception as e:
        st.error(f"Error: {e}")
