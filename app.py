import streamlit as st
import tempfile
import os
from moviepy.editor import VideoFileClip, vfx

st.set_page_config(page_title="Auto Motion Video", page_icon="🎬", layout="centered")

st.title("🎬 Auto Motion Video Editor")
st.write("Unggah video Anda, atur efek motion, lalu unduh hasilnya langsung dari HP atau PC.")

uploaded_file = st.file_uploader("Unggah video Anda (MP4, MOV, AVI)", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    st.video(uploaded_file)
    
    st.subheader("Pengaturan Auto Motion")
    speed = st.slider("Kecepatan Motion (Speed Rate)", 0.5, 3.0, 1.5, 0.1)
    
    if st.button("Proses Video Sekarang"):
        with st.spinner("Sedang memproses video... Mohon tunggu sebentar."):
            # Simpan file unggahan ke file sementara
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tfile:
                tfile.write(uploaded_file.read())
                temp_input_path = tfile.name
            
            output_path = temp_input_path.replace('.mp4', '_processed.mp4')
            
            try:
                # Muat video menggunakan MoviePy
                clip = VideoFileClip(temp_input_path)
                
                # Terapkan efek auto motion (perubahan kecepatan)
                final_clip = clip.fx(vfx.speedx, speed)
                
                # Render video hasil olahan
                final_clip.write_videofile(
                    output_path, 
                    codec='libx264', 
                    audio_codec='aac', 
                    preset='ultrafast',
                    logger=None
                )
                
                # Tutup koneksi file
                clip.close()
                final_clip.close()
                
                st.success("Video berhasil diproses!")
                st.video(output_path)
                
                # Sediakan tombol download video
                with open(output_path, "rb") as file:
                    st.download_button(
                        label="⬇️ Download Video Hasil Edit",
                        data=file,
                        file_name="auto_motion_video.mp4",
                        mime="video/mp4"
                    )
                    
            except Exception as e:
                st.error(f"Terjadi kesalahan saat memproses video: {e}")
            
            finally:
                # Bersihkan file temporary setelah selesai
                if os.path.exists(temp_input_path):
                    os.remove(temp_input_path)
