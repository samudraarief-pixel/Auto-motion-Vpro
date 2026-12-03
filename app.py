import streamlit as st

st.set_page_config(page_title="Auto Motion Video", page_icon="🎬", layout="centered")

st.title("🎬 Auto Motion Video Editor")
st.write("Aplikasi edit video auto motion sederhana yang bisa diakses dari HP dan PC.")

# Fitur Upload Video
uploaded_file = st.file_uploader("Unggah video Anda (MP4, MOV, AVI)", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    st.video(uploaded_file)
    
    st.subheader("Pengaturan Auto Motion")
    speed = st.slider("Kecepatan Motion (Speed Rate)", 0.5, 3.0, 1.5, 0.1)
    
    if st.button("Proses Video"):
        st.info(f"Video sedang diproses dengan tingkat kecepatan: {speed}x...")
        # Fitur pengolah video otomatis akan kita aktifkan di tahap berikutnya
