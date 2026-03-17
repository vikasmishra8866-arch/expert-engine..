import streamlit as st
import io
import time

# Library import with safety check
try:
    from pikepdf import Pdf, PasswordError
except ImportError:
    st.error("Technical Error: 'pikepdf' library is missing in requirements.txt")

# Page Configuration for Premium Look
st.set_page_config(
    page_title="Vikas Mishra | PDF Pro",
    page_icon="🔓",
    layout="centered"
)

# Custom CSS for Dark Modern Theme
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
    }
    .dev-label {
        text-align: center;
        color: #00d4ff;
        font-weight: bold;
        padding: 10px;
        border: 1px solid #00d4ff;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Header Section
st.title("🔓 Professional PDF Unlocker")
st.markdown(f"<div class='dev-label'>Developed by: VIKAS MISHRA</div>", unsafe_allow_html=True)
st.write("---")

# File Upload
uploaded_file = st.file_uploader("Apni Locked PDF file yahan upload karein", type=["pdf"])
password = st.text_input("PDF ka password enter karein", type="password")

if st.button("Unlock PDF"):
    if uploaded_file is not None and password:
        try:
            with st.spinner('Processing...'):
                # Read the uploaded file
                input_pdf = io.BytesIO(uploaded_file.read())
                
                # Try to open with password
                with Pdf.open(input_pdf, password=password) as pdf:
                    output_pdf = io.BytesIO()
                    pdf.save(output_pdf)
                    output_pdf.seek(0)
                    
                    st.success("✅ Success! Aapki file unlock ho gayi hai.")
                    st.balloons()
                    
                    st.download_button(
                        label="📥 Download Unlocked PDF",
                        data=output_pdf,
                        file_name=f"Unlocked_{uploaded_file.name}",
                        mime="application/pdf"
                    )
        except Exception as e:
            if "password" in str(e).lower():
                st.error("❌ Galat Password! Kripya sahi password dalein.")
            else:
                st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Kripya file upload karein aur password enter karein.")

st.markdown("---")
st.caption("Safe & Secure: Hum aapka data save nahi karte.")
