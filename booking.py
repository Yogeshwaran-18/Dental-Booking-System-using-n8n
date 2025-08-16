import streamlit as st
import requests
from datetime import datetime
from streamlit_lottie import st_lottie
import json

# Function to load Lottie animation from URL
def load_lottie_url(url):
    try:
        r = requests.get(url)
        if r.status_code == 200:
            return r.json()
    except:
        return None
    return None

# Load animation
lottie_booking = load_lottie_url("https://lottie.host/8a9d235d-8f4c-4df8-8f41-70f2ef78b6cd/UvIPNUSuFw.json")

# Page config
st.set_page_config(page_title="Dental Appointment", page_icon="🦷", layout="centered")

# Custom CSS
st.markdown("""
    <style>
        .title {
            font-size:40px;
            font-weight:600;
            text-align:center;
            color:#2C3E50;
        }
        .subtext {
            font-size:18px;
            text-align:center;
            color:#34495E;
        }
        .stButton>button {
            background-color: #1abc9c;
            color: white;
            font-size: 18px;
            border-radius: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# Title and animation
st.markdown('<div class="title">Book Your Appointment</div>', unsafe_allow_html=True)
st.markdown('<div class="subtext">Please fill in your details to book your consultation</div>', unsafe_allow_html=True)

# Show animation only if it loads
if lottie_booking:
    st_lottie(lottie_booking, height=300, key="booking")

# Form layout
with st.form("appointment_form"):
    name = st.text_input("🧑 Your Name")
    email = st.text_input("📧 Your Email")
    appt_type = st.selectbox("🩺 Appointment Type", ["Dental", "Eye", "General"])
    date = st.date_input("📅 Preferred Date")
    

    # Convert to 12-hour format and display
    #formatted_time = time.strftime("%I:%M %p")
    #st.markdown(f"🕒 You selected: **{formatted_time}**")
    hour = st.selectbox("Hour", list(range(1, 13)))
    minute = st.selectbox("Minute", list(range(0, 60, 5)))
    period = st.selectbox("AM/PM", ["AM", "PM"])

    # Convert to 24-hour time
    if period == "PM" and hour != 12:
        hour += 12
    if period == "AM" and hour == 12:
        hour = 0

    from datetime import time as dt_time
    final_time = dt_time(hour, minute)
    formatted_time = final_time.strftime("%I:%M %p")
    st.markdown(f"You selected: **{formatted_time}**")


    submitted = st.form_submit_button("Submit")

    if submitted:
        if name and email:
            payload = {
                "patient_name": name,
                "email": email,
                "appointment_type": appt_type,
                "appointment_date": str(date),
                "appointment_time": formatted_time
            }

            with st.spinner("⏳ Booking your appointment..."):
                response = requests.post(
                    "https://yogesh18.app.n8n.cloud/webhook-test/51a5169f-c069-4e9c-83d6-571f945fccd5",
                    json=payload
                )

            if response.ok:
                st.success("✅ Appointment booked successfully! A confirmation email will be sent.")
            else:
                st.error("❌ Failed to book appointment. Please try again.")
        else:
            st.warning("⚠️ Please fill in both your name and email.")
