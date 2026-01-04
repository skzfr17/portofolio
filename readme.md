# Audio Transcription Project

## Deskripsi
Project ini menggunakan **Whisper (OpenAI)** untuk melakukan **transkripsi audio** (.wav / .mp3) menjadi teks.  
Selain transkripsi standar, project ini juga menguji pengaruh **pre-processing / audio cleaning** terhadap kualitas hasil transkripsi.  

- **Input:** File audio (.wav / .mp3)  
- **Output:** Teks transkripsi  

---

## Fitur
- Upload file audio langsung di **Jupyter Notebook**  
- Model Whisper **base** untuk transkripsi  
- Perbandingan hasil **dengan cleaning** dan **tanpa cleaning**  
- Memutar audio di notebook sebelum transkripsi  
- Hasil transkripsi muncul langsung di bawah audio  

---

## Install dependencies
Install dependencies menggunakan file requirements.txt dengan menjalankan kode:
pip install -r requirements.txt

**Catatan: Untuk Windows, ffmpeg wajib ada di PATH jika menggunakan openai-whisper.**

## Eksperimen: Audio Cleaning vs Tanpa Cleaning
Untuk menguji pengaruh pre-processing audio:
1. Tanpa cleaning dan whisper
Input langsung dari file audio mentah

2. Dengan cleaning dan whisper
Audio dibersihkan terlebih dahulu (misal: noise reduction, normalize, bandpass filter)
Model Whisper digunakan untuk transkripsi
Hasil dibandingkan dengan audio mentah

**Tujuan**: Menilai apakah pre-processing meningkatkan akurasi transkripsi, terutama untuk audio dengan noise tinggi.

## Hasil
1. Tanpa Cleaning dan Whisper
    - Hardvard.wav
        [text](transcript/harvard_transcript.txt)
    - jackhammer.wav
        [text](transcript/jackhammer_transcript.txt)
2. Dengan Cleaning dan Whisper
    [text](transcript/transcription_clean_whisper.txt)

### Author

**Bayyinahtun Dwi Sumatri**
**Computer Science Student | Portfolio Project**