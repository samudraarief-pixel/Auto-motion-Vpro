import streamlit as st
import tempfile
import os
from moviepy.editor import VideoFileClip, vfx
import whisper

st.set_page_config(page_title="Auto Motion & Video Tools", page_icon="🎬", layout="centered")

st.title("🎬 Multi-Tool Video Editor")
st.write("Edit video, potong, beri efek motion/reverse, dan buat subtitle otomatis langsung dari HP atau PC.")

uploaded_file = st.file_uploader("Unggah video Anda (MP4, MOV, AVI)", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    # Simpan file unggahan sementara
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tfile:
        tfile.write(uploaded_file.read())
        input_path = tfile.name

    st.video(input_path)
    st.divider()

    # Menu Navigasi Fitur
    tab1, tab2, tab3, tab4 = st.tabs(["🚀 Auto Motion & Speed", "✂️ Trim / Clipping", "🎨 Filter & Reverse", "🎙️ Subtitle Otomatis"])

    # TAB 1: AUTO MOTION & SPEED
    with tab1:
        st.subheader("Pengaturan Kecepatan & Motion")
        speed = st.slider("Pilih Kecepatan Video", 0.2, 3.0, 1.5, 0.1)
        
        if st.button("Proses Motion", key="btn_motion"):
            with st.spinner("Memproses efek motion..."):
                output_path = input_path.replace('.mp4', '_motion.mp4')
                clip = VideoFileClip(input_path)
                final_clip = clip.fx(vfx.speedx, speed)
                final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac', preset='ultrafast', logger=None)
                clip.close()
                final_clip.close()
                
                st.success("Selesai!")
                st.video(output_path)
                with open(output_path, "rb") as f:
                    st.download_button("⬇️ Download Result", f, file_name="motion_video.mp4", mime="video/mp4")

    # TAB 2: TRIMMING / CLIPPING
    with tab2:
        st.subheader("Pemotongan Durasi Video")
        clip_temp = VideoFileClip(input_path)
        max_duration = float(clip_temp.duration)
        clip_temp.close()
        
        start_time, end_time = st.slider("Pilih Rentang Waktu (Detik)", 0.0, max_duration, (0.0, min(10.0, max_duration)))
        
        if st.button("Potong Video", key="btn_trim"):
            with st.spinner("Memotong video..."):
                output_path = input_path.replace('.mp4', '_trimmed.mp4')
                clip = VideoFileClip(input_path).subclip(start_time, end_time)
                clip.write_videofile(output_path, codec='libx264', audio_codec='aac', preset='ultrafast', logger=None)
                clip.close()
                
                st.success("Video berhasil dipotong!")
                st.video(output_path)
                with open(output_path, "rb") as f:
                    st.download_button("⬇️ Download Hasil Potongan", f, file_name="trimmed_video.mp4", mime="video/mp4")

    # TAB 3: FILTER & REVERSE
    with tab3:
        st.subheader("Efek Visual & Pemutar Balik")
        enable_reverse = st.checkbox("Putar Balik Video (Reverse)")
        color_filter = st.selectbox("Efek Warna", ["Normal", "Hitam Putih (Black & White)", "Cermin (Mirror Horizontal)"])
        
        if st.button("Terapkan Efek", key="btn_filter"):
            with st.spinner("Menerapkan efek..."):
                output_path = input_path.replace('.mp4', '_filter.mp4')
                clip = VideoFileClip(input_path)
                
                if enable_reverse:
                    clip = clip.fx(vfx.time_mirror)
                if color_filter == "Hitam Putih (Black & White)":
                    clip = clip.fx(vfx.blackwhite)
                elif color_filter == "Cermin (Mirror Horizontal)":
                    clip = clip.fx(vfx.mirror_x)
                    
                clip.write_videofile(output_path, codec='libx264', audio_codec='aac', preset='ultrafast', logger=None)
                clip.close()
                
                st.success("Efek berhasil diterapkan!")
                st.video(output_path)
                with open(output_path, "rb") as f:
                    st.download_button("⬇️ Download Hasil Efek", f, file_name="effect_video.mp4", mime="video/mp4")

    # TAB 4: SUBTITLE OTOMATIS
    with tab4:
        st.subheader("Generate Subtitle dari Suara Video")
        st.write("Fitur ini mengekstrak audio lalu mendeteksi percakapan secara otomatis.")
        
        if st.button("Generate Subtitle", key="btn_sub"):
            with st.spinner("Menganalisis audio dan membuat subtitle (membutuhkan waktu sejenak)..."):
                try:
                    # Load model Whisper ringan (tiny/base)
                    model = whisper.load_model("tiny")
                    result = model.transcribe(input_path)
                    
                    st.success("Subtitle berhasil diekstrak!")
                    st.text_area("Teks Subtitle (SRT / Transcript):", result["text"], height=200)
                    
                    # Buat file SRT sederhana
                    srt_content = ""
                    for i, segment in enumerate(result["segments"], start=1):
                        srt_content += f"{i}\n{segment['start']:.2f} --> {segment['end']:.2f}\n{segment['text']}\n\n"
                    
                    st.download_button("⬇️ Download File Subtitle (.srt)", srt_content, file_name="subtitle.srt", mime="text/plain")
                except Exception as e:
                    st.error(f"Gagal memproses subtitle: {e}")
