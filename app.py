import streamlit as st
from analysis import analyze_health
from pdfcode import extract_values_from_pdf

st.set_page_config(
    page_title="AI Medical Report Analyzer",
    page_icon="🩺",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 40px;
    font-weight: 700;
    color: darkblue;
    margin-bottom: 5px;
}
.sub-title {
    font-size: 18px;
    color: gray;
    margin-bottom: 20px;
}
.result-card {
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 16px;
    border: 1px solid lightgray;
}
.card-title {
    font-size: 22px;
    font-weight: 700;
    margin-bottom: 8px;
}
.card-status {
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 8px;
}
.card-text {
    font-size: 16px;
    color: black;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

# ---------- session state defaults ----------
if "gender" not in st.session_state:
    st.session_state.gender = "Male"
if "hemoglobin" not in st.session_state:
    st.session_state.hemoglobin = 13.5
if "total_cholesterol" not in st.session_state:
    st.session_state.total_cholesterol = 180
if "ldl" not in st.session_state:
    st.session_state.ldl = 100
if "hdl" not in st.session_state:
    st.session_state.hdl = 50
if "blood_sugar" not in st.session_state:
    st.session_state.blood_sugar = 100
if "blood_pressure" not in st.session_state:
    st.session_state.blood_pressure = 120

# Header
st.markdown('<div class="main-title">🩺 AI Medical Report Analyzer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Upload a medical report or enter values manually for a simple health analysis.</div>',
    unsafe_allow_html=True
)

st.info("⚠️ This tool provides educational analysis only. Please consult a doctor for medical advice.")

# Upload section
st.divider()
st.subheader("📄 Upload Medical Report")

uploaded_file = st.file_uploader(
    "Upload your medical report (PDF)",
    type=["pdf"]
)

pdf_uploaded = False

if uploaded_file is not None:
    extracted_values = extract_values_from_pdf(uploaded_file)

    if extracted_values:
        # save only if value found
        if extracted_values.get("hemoglobin") is not None:
            st.session_state.hemoglobin = float(extracted_values["hemoglobin"])
        if extracted_values.get("total_cholesterol") is not None:
            st.session_state.total_cholesterol = int(extracted_values["total_cholesterol"])
        if extracted_values.get("ldl") is not None:
            st.session_state.ldl = int(extracted_values["ldl"])
        if extracted_values.get("hdl") is not None:
            st.session_state.hdl = int(extracted_values["hdl"])
        if extracted_values.get("blood_sugar") is not None:
            st.session_state.blood_sugar = int(extracted_values["blood_sugar"])
        if extracted_values.get("blood_pressure") is not None:
            st.session_state.blood_pressure = int(extracted_values["blood_pressure"])

        pdf_uploaded = True
        st.success("✅ PDF uploaded and values extracted successfully")

        # Debug view
        st.write("Extracted Values from PDF:")
        st.json(extracted_values)
    else:
        st.error("❌ Could not read the PDF properly")

st.divider()

# Sidebar inputs
st.sidebar.title("Enter Medical Values")

gender = st.sidebar.selectbox(
    "Gender",
    ["Male", "Female"],
    index=0 if st.session_state.gender == "Male" else 1
)

hemoglobin = st.sidebar.number_input(
    "Hemoglobin (g/dL)",
    min_value=1.0,
    max_value=25.0,
    step=0.1,
    value=float(st.session_state.hemoglobin)
)

total_cholesterol = st.sidebar.number_input(
    "Total Cholesterol (mg/dL)",
    min_value=1,
    max_value=500,
    step=1,
    value=int(st.session_state.total_cholesterol)
)

ldl = st.sidebar.number_input(
    "LDL Cholesterol (mg/dL)",
    min_value=1,
    max_value=300,
    step=1,
    value=int(st.session_state.ldl)
)

hdl = st.sidebar.number_input(
    "HDL Cholesterol (mg/dL)",
    min_value=1,
    max_value=150,
    step=1,
    value=int(st.session_state.hdl)
)

blood_sugar = st.sidebar.number_input(
    "Blood Sugar (mg/dL)",
    min_value=1,
    max_value=500,
    step=1,
    value=int(st.session_state.blood_sugar)
)

blood_pressure = st.sidebar.number_input(
    "Systolic Blood Pressure (mmHg)",
    min_value=1,
    max_value=250,
    step=1,
    value=int(st.session_state.blood_pressure)
)

# update state from manual edits
st.session_state.gender = gender
st.session_state.hemoglobin = hemoglobin
st.session_state.total_cholesterol = total_cholesterol
st.session_state.ldl = ldl
st.session_state.hdl = hdl
st.session_state.blood_sugar = blood_sugar
st.session_state.blood_pressure = blood_pressure

analyze = st.sidebar.button("Analyze Report", use_container_width=True)

# Top metrics
st.subheader("Entered Values")

col1, col2, col3 = st.columns(3)
col1.metric("Hemoglobin", f"{hemoglobin} g/dL")
col2.metric("Total Cholesterol", f"{total_cholesterol} mg/dL")
col3.metric("Blood Sugar", f"{blood_sugar} mg/dL")

col4, col5, col6 = st.columns(3)
col4.metric("LDL", f"{ldl} mg/dL")
col5.metric("HDL", f"{hdl} mg/dL")
col6.metric("Systolic BP", f"{blood_pressure} mmHg")

st.divider()

run_analysis = analyze or pdf_uploaded

if run_analysis:
    if (
        hemoglobin <= 0 or
        total_cholesterol <= 0 or
        ldl <= 0 or
        hdl <= 0 or
        blood_sugar <= 0 or
        blood_pressure <= 0
    ):
        st.error("❌ Invalid input. Values cannot be 0 or negative.")
        st.stop()

    with st.spinner("Analyzing medical values..."):
        results = analyze_health(
            hemoglobin,
            total_cholesterol,
            ldl,
            hdl,
            blood_sugar,
            blood_pressure,
            gender
        )

    st.success("✅ Analysis completed successfully")
    st.subheader("Health Analysis Result")

    abnormal_count = 0

    for item in results:
        status = item["status"].lower()

        if status in ["normal", "optimal", "good"]:
            bg_color = "lightgreen"
            border_color = "green"
            title_color = "darkgreen"
            text_color = "black"
        elif status in ["borderline"]:
            bg_color = "lightblue"
            border_color = "blue"
            title_color = "darkblue"
            text_color = "black"
            abnormal_count += 1
        elif status in ["error"]:
            bg_color = "lightyellow"
            border_color = "orange"
            title_color = "darkorange"
            text_color = "black"
            abnormal_count += 1
        else:
            bg_color = "mistyrose"
            border_color = "red"
            title_color = "darkred"
            text_color = "black"
            abnormal_count += 1

        precautions_html = ""
        for precaution in item["precautions"]:
            precautions_html += f'<div class="card-text" style="color:{text_color};">• {precaution}</div>'

        st.markdown(f"""
        <div class="result-card" style="background-color:{bg_color}; border-left:8px solid {border_color};">
            <div class="card-title" style="color:{title_color};">{item['title']}</div>
            <div class="card-status" style="color:{title_color};">Status: {item['status']}</div>
            <div class="card-text" style="color:{text_color};">{item['message']}</div>
            <br>
            <div class="card-text" style="color:{text_color};"><b>Precautions:</b></div>
            {precautions_html}
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Overall Summary")

    total_params = len(results)
    normal_count = total_params - abnormal_count
    health_score = int((normal_count / total_params) * 100)

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Total Parameters", total_params)
    col_b.metric("Normal", normal_count)
    col_c.metric("Need Attention", abnormal_count)

    st.progress(health_score / 100)
    st.write(f"Health Score: {health_score}/100")

    if abnormal_count == 0:
        st.success("Overall Health Status: Good. All entered parameters are in a healthy or acceptable range.")
    elif abnormal_count <= 2:
        st.warning("Overall Health Status: Fair. A few parameters need attention.")
    else:
        st.error("Overall Health Status: Needs Attention. Multiple parameters are outside the healthy range.")