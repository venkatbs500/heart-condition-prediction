# app.py
import streamlit as st
from logic import heart_prediction  # ✅ import from your renamed file

st.set_page_config(page_title="Heart Sound Checker", page_icon="🫀")

st.title("🫀 Chronic Heart Disease Detection")
st.markdown("Chronic heart failure (CHF) is a long-term condition where the heart cannot pump blood effectively to meet the body’s needs. It often results from underlying issues like coronary artery disease, high blood pressure, or previous heart attacks. Common symptoms include shortness of breath, fatigue, swelling in the legs, and fluid retention. Over time, CHF can worsen, affecting quality of life and increasing the risk of hospitalization or death. Treatment focuses on lifestyle changes, medications, and sometimes medical devices or surgery to manage symptoms and slow progression. Regular monitoring and early intervention are key to improving outcomes in chronic heart failure patients.")
st.markdown("""
This AI-powered tool analyzes heartbeat sounds to detect potential signs of chronic heart conditions.  
Upload a `.wav` file of a heartbeat and get results instantly.
""")

# Upload audio
audio_file = st.file_uploader("Upload a heartbeat .wav file", type=["wav"])

if audio_file is not None:
    with open("temp.wav", "wb") as f:
        f.write(audio_file.read())

    st.audio("temp.wav", format="audio/wav")

    if st.button("Analyze"):
        with st.spinner("Analyzing heartbeat..."):
            result, confidence = heart_prediction("temp.wav")

        st.subheader("🩺 Result:")
        if result == "normal":
            st.success(f"✅ Heart condition is **normal** (Confidence: {confidence:.2f})")
        else:
            st.error(f"⚠️ **{result.upper()} detected**! Go to doctor at once. (Confidence: {confidence:.2f})")

st.title("🫀Tips to keep Heart Healthy.")
st.markdown("""

1. Eat a balanced diet – Include fruits, vegetables, whole grains, lean proteins, and healthy fats. Avoid excess salt, sugar, and processed foods.
2. Exercise regularly – Aim for at least 30 minutes of moderate activity like walking, cycling, or swimming most days of the week.
3. Avoid smoking and limit alcohol – Smoking harms blood vessels, and too much alcohol can raise blood pressure.
4. Manage stress – Practice relaxation techniques like meditation, yoga, or deep breathing.
5. Get regular checkups – Monitor blood pressure, cholesterol, and blood sugar to catch risks early.
""")