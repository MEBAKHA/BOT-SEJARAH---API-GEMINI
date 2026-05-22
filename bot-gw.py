import cv2
import os
import time
import subprocess
from google import genai
from gtts import gTTS

# =====================================================================
# PENTING: Masukkan API Key Gemini kamu di bawah ini saat running lokal.
# JANGAN mengunggah API Key asli kamu ke GitHub publik demi keamanan!
# =====================================================================
API_KEY = "MASUKKAN_API_KEY_GEMINI_KAMU_DISINI"

# Inisialisasi klien AI Gemini
client = genai.Client(api_key=API_KEY)

def speak_background(text):
    """Mengubah teks menjadi suara Google Indonesia asli dan memutarnya di latar belakang"""
    print("[Bot]: 🔊 Membuat suara Google Indonesia...")
    
    # Bersihkan karakter markdown agar pembacaan lebih natural
    clean_text = text.replace("*", "").replace("#", "").replace("- ", "")
    
    try:
        # Gunakan gTTS dengan bahasa 'id' untuk suara Indonesia asli
        tts = gTTS(text=clean_text, lang='id', slow=False)
        filename = "sejarah_output.mp3"
        
        # Hapus file lama jika masih ada agar tidak bentrok
        if os.path.exists(filename):
            try: os.remove(filename)
            except: filename = f"sejarah_{int(time.time())}.mp3"
            
        tts.save(filename)
        
        print("[Bot]: 🗣️ Suara Google sedang berbicara...")
        
        # Memutar MP3 menggunakan Windows Media Player lewat PowerShell tersembunyi
        file_path = os.path.abspath(filename)
        perintah = (
            f'powershell -WindowStyle Hidden -Command '
            f'"$player = New-Object -ComObject WMPlayer.OCX; '
            f'$player.url = \'{file_path}\'; '
            f'$player.controls.play(); '
            f'while ($player.playState -ne 1) {{ Start-Sleep -Milliseconds 100 }}"'
        )
        
        # Jalankan di proses terpisah (Asynchronous) agar kamera TIDAK NOT RESPONDING
        subprocess.Popen(perintah, shell=True)
        
    except Exception as e:
        print(f"[Error Suara]: {e}")

def analisis_objek(image_path):
    """Mengirim foto ke Gemini dengan instruksi super singkat agar cepat kilat"""
    print("[Bot]: 📤 Mengirim gambar ke AI...")
    image_file = client.files.upload(file=image_path)
    
    prompt = (
        "Sebutkan nama benda ini dan berikan 2 kalimat saja tentang fakta unik atau sejarahnya "
        "dalam Bahasa Indonesia yang santai. Langsung ke inti jawaban tanpa basa-basi."
    )
    
    print("[Bot]: 🧠 Memproses respons...")
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[image_file, prompt]
    )
    
    return response.text

def main():
    if API_KEY == "MASUKKAN_API_KEY_GEMINI_KAMU_DISINI" or not API_KEY:
        print("[Error]: API Key Gemini belum diisi! Silakan isi variabel API_KEY di dalam kode.")
        return

    # Menggunakan indeks 1 untuk webcam Logi kamu (sesuaikan ke 0 atau 2 jika kamera tidak muncul)
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)
    
    if not cap.isOpened():
        print("[Error]: Webcam tidak terdeteksi! Coba ganti indeks ke 0 atau 2 jika gagal.")
        return

    print("\n==============================================")
    print("      BOT SEJARAH KILAT + GOOGLE ID v2.0       ")
    print("==============================================")
    print("-> Tekan [SPASI] untuk analisis instan + suara.")
    print("-> Tekan [Q] untuk keluar.")
    print("----------------------------------------------")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[Error]: Gagal membaca feed kamera.")
            break

        # Tampilkan jendela live cam
        cv2.imshow('Eksperimen Kamera (Tekan SPASI untuk Foto)', frame)

        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' '):
            print("\n[Bot]: 📸 Mengambil gambar...")
            img_name = "temp_fast.jpg"
            
            # Perkecil ukuran gambar agar upload instan
            small_frame = cv2.resize(frame, (640, 480))
            cv2.imwrite(img_name, small_frame, [int(cv2.IMWRITE_JPEG_QUALITY), 60])
            
            try:
                # Ambil teks dari AI
                hasil_cerita = analisis_objek(img_name)
                
                print("\n=== HASIL (CEPAT) ===")
                print(hasil_cerita)
                print("=====================\n")
                
                if os.path.exists(img_name):
                    try: os.remove(img_name)
                    except: pass
                
                # Panggil fungsi suara (Suara Google Indonesia Asli)
                speak_background(hasil_cerita)
                
            except Exception as e:
                print(f"[Error]: {e}")
                
            print("\n[Bot]: Siap lagi! Tekan SPASI.")

        elif key == ord('q'):
            print("\nProgram ditutup.")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()