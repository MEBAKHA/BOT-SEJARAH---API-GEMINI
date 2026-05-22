# 📸 Bot Eksperimen Sejarah Objek (Gemini AI)

Bot Python ini menggunakan webcam untuk menangkap gambar objek, mengirimkannya ke Google Gemini API (menggunakan model `gemini-2.5-flash`), lalu memberikan penjelasan sejarah singkat mengenai objek tersebut lewat teks dan suara Google Assistant Bahasa Indonesia secara instan.

## ✨ Fitur
- **Analisis Cepat:** Menggunakan Gemini 2.5 Flash untuk respons kilat.
- **Suara Google Indonesia:** Menggunakan `gTTS` yang diputar di latar belakang (*asynchronous*) agar kamera tidak macet/*not responding*.
- **Ringan:** Gambar otomatis dikompres sebelum diunggah untuk menghemat kuota dan mempercepat proses.

## 🛠️ Persyaratan Sistem
Sebelum menjalankan, pastikan kamu sudah menginstal pustaka berikut di dalam lingkungan Python kamu (atau di dalam `.venv` jika menggunakannya):

```bash
pip install opencv-python google-genai gtts# BOT-SEJARAH---API-GEMINI
