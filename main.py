import streamlit as st
import joblib
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Social Media Addiction Prediction", layout="wide")

# ---------------- LOAD MODEL ----------------
model = joblib.load("social_media_addiction_model.pkl")

# ---------------- BACKGROUND STYLE ----------------
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

[data-testid="stSidebar"] {
    background: rgba(0, 0, 0, 0.8);
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton>button {
    background-color: #1f77b4;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
}

.result-card {
    background: rgba(0,0,0,0.6);
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    color: white;
    font-size: 24px;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN PAGE ----------------
if not st.session_state.logged_in:

    st.markdown("<h1 style='text-align:center;'>🔐 Social Media Addiction Prediction System</h1>", unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

# ---------------- MAIN APP ----------------
else:

    st.sidebar.title("📋 Menu")

    menu = st.sidebar.radio(
        "Go to",
        ["Home", "Prediction", "About Project", "Developer", "Logout"]
    )

    # ---------------- HOME PAGE ----------------
    if menu == "Home":
        st.markdown("<h1>🏠 Welcome</h1>", unsafe_allow_html=True)

        st.markdown("""
        <div class='result-card'>
        <b>Social Media Addiction Prediction Using Machine Learning</b><br><br>
        This project predicts addiction levels based on user behavior and usage patterns.
        </div>
        """, unsafe_allow_html=True)

    # ---------------- PREDICTION PAGE ----------------
    elif menu == "Prediction":

        st.markdown("<h1>📊 Prediction Page</h1>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            age = st.number_input("Age", min_value=10, max_value=100)
            gender = st.selectbox("Gender", ["Male", "Female"])
            usage = st.number_input("Average Daily Usage Hours")
            sleep = st.number_input("Sleep Hours Per Night")
            mental = st.number_input("Mental Health Score (1-10)", min_value=1, max_value=10)

        with col2:
            conflicts = st.number_input("Conflicts Over Social Media")
            academic = st.selectbox("Academic Level", ["High School", "Undergraduate", "Graduate"])
            platform = st.selectbox("Most Used Platform", ["Instagram", "Facebook", "YouTube", "WhatsApp"])
            academic_perf = st.selectbox("Affects Academic Performance", ["Yes", "No"])
            relationship = st.selectbox("Relationship Status", ["Single", "In Relationship", "Complicated"])

        # Encoding
        gender = 1 if gender == "Male" else 0
        academic = {"High School": 0, "Undergraduate": 1, "Graduate": 2}[academic]
        platform = {"Instagram": 0, "Facebook": 1, "YouTube": 2, "WhatsApp": 3}[platform]
        academic_perf = 1 if academic_perf == "Yes" else 0
        relationship = {"Single": 0, "In Relationship": 1, "Complicated": 2}[relationship]

        # Default country
        country = 0

        if st.button("Predict"):

            input_data = pd.DataFrame([[age, gender, academic, country, usage,
                                        platform, academic_perf, sleep,
                                        mental, relationship, conflicts]],
                                      columns=[
                                          "Age", "Gender", "Academic_Level", "Country",
                                          "Avg_Daily_Usage_Hours", "Most_Used_Platform",
                                          "Affects_Academic_Performance",
                                          "Sleep_Hours_Per_Night",
                                          "Mental_Health_Score",
                                          "Relationship_Status",
                                          "Conflicts_Over_Social_Media"
                                      ])

            prediction = model.predict(input_data)[0]

            if prediction == 0:
                result = "🟢 Low Addiction"
            elif prediction == 1:
                result = "🟡 Moderate Addiction"
            else:
                result = "🔴 High Addiction"

            st.markdown(f"""
            <div class='result-card'>
            Prediction Result:<br><br>
            {result}
            </div>
            """, unsafe_allow_html=True)

    # ---------------- ABOUT PAGE ----------------
    elif menu == "About Project":

        st.markdown("<h1>ℹ About Project</h1>", unsafe_allow_html=True)

        st.markdown("""
        <div class='result-card'>
        <b>Project Title:</b> Social Media Addiction Prediction Using Machine Learning<br><br>
        <b>Algorithm Used:</b> Random Forest Classifier<br><br>
        <b>Dataset Size:</b> 705 Records<br><br>
        <b>Objective:</b> Predict social media addiction level based on user behavior.
        </div>
        """, unsafe_allow_html=True)

    # ---------------- DEVELOPER PAGE ----------------
    elif menu == "Developer":

        st.markdown("<h1>👨‍💻 Developer</h1>", unsafe_allow_html=True)

        st.markdown("""
        <div class='result-card'>
        Final Year Project<br><br>
        Developed using:<br>
        Python<br>
        Machine Learning<br>
        Streamlit<br>
        Random Forest Algorithm
        </div>
        """, unsafe_allow_html=True)

    # ---------------- LOGOUT ----------------
    elif menu == "Logout":
        st.session_state.logged_in = False
        st.success("Logged out successfully")
        st.rerun()