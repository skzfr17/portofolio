import streamlit as st
import whisper
import tempfile

# ======== APP TITLE ========
st.title("Audio Transcription Demo")
st.write("Upload file audio (.wav / .mp3)")

# ======== LOAD MODEL ========
@st.cache_resource
def load_whisper_model():
    return whisper.load_model("base")

model = load_whisper_model()

# ======== FILE UPLOADER ========
uploaded_file = st.file_uploader("Upload audio", type=["wav", "mp3"])

if uploaded_file:
    st.audio(uploaded_file) 
    
    with st.spinner("Memproses audio, tunggu sebentar..."):
        # simpan sementara file audio
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(uploaded_file.read())
            tmp_path = tmp_file.name
        
        result = model.transcribe(tmp_path)
    
    st.success("Selesai")
    st.text_area("Transkripsi", value=result["text"], height=200)