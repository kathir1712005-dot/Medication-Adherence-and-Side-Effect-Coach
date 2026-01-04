import streamlit as st

st.set_page_config(page_title="Medication Coach")

st.title("💊 Medication Adherence & Side-Effect Coach")

st.warning(
    "This app provides general medication information only. "
    "It is NOT medical advice. For emergencies, call local emergency services."
)

st.header("Today's Medications")

meds = [
    {"name": "Omeprazole", "time": "7:30 AM"},
    {"name": "Lisinopril", "time": "8:00 AM"},
    {"name": "Metformin", "time": "8:00 AM"},
    {"name": "Metformin", "time": "8:00 PM"},
    {"name": "Atorvastatin", "time": "9:00 PM"}
]

drug_missed_dose = {
    "Omeprazole": "Take when remembered before a meal. Skip if close to next dose.",
    "Lisinopril": "Take as soon as remembered unless close to next dose. Do NOT double.",
    "Metformin": "Take with food when remembered unless close to next dose.",
    "Atorvastatin": "Take the same day when remembered. Skip if near next dose."
}

for med in meds:
    st.subheader(f"{med['name']} – {med['time']}")
    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"✅ Taken {med['name']} {med['time']}"):
            st.success("Dose recorded as taken.")
    with col2:
        if st.button(f"❌ Missed {med['name']} {med['time']}"):
            st.info(drug_missed_dose[med["name"]])
            st.caption("Source: MedlinePlus.gov")

st.divider()

st.header("🩺 Side-Effect Checker")

symptom = st.selectbox(
    "Select a symptom:",
    ["", "Nausea", "Dizziness", "Muscle pain", "Trouble breathing / swelling of face"]
)

if symptom:
    if "Trouble breathing" in symptom:
        st.error("🚨 EMERGENCY: Call emergency services immediately.")
    elif symptom == "Muscle pain":
        st.warning("Contact your doctor if severe or persistent.")
    else:
        st.success("Common side effect. Monitor and rest.")
