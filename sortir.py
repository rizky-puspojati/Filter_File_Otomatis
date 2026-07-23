import os
from dotenv import load_dotenv
import shutil
import fitz #alat pembuka pdf
from groq import Groq

print("======== Sistem Pengatur File Otomatis ========")

load_dotenv()
#konfigurasi
api_key_groq = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key_groq)


def baca_pdf(lokasi_file):
    try:
        dokumen = fitz.open(lokasi_file)
        if len(dokumen) > 0:
            teks = dokumen[0].get_text() #baca halaman pertama
            return teks[:1000] #ambil 400 huruf
        return ""
    except Exception as e:
        print(f"Gagal membaca PDF ({lokasi_file}) : {e}")
        return ""


def tanya_ai(teks, nama_file=""):

    nama_huruf_kecil = nama_file.lower()

    if "kcb" in nama_huruf_kecil:
        return "tugas_KCB"
    elif "jarkom" in nama_huruf_kecil:
        return "tugas_jarkom"
    elif "rpl" in nama_huruf_kecil:
        return "tugas_RPL"
    elif any(kata in nama_huruf_kecil for kata in ["pweb", "pemweb", "laravel", "livewire"]):
        return "tugas_kuliah_pemrogramman_web"
    elif "sertifikat" in nama_huruf_kecil:
        return "Dokumen_Sertifikat"
    elif "jurnal" in nama_huruf_kecil:
        return "Jurnal_Penelitian"
    elif any(kata in nama_huruf_kecil for kata in ["pbo", "inheritince"]):
        return "tugas_PBO"
    elif "ADS" in nama_huruf_kecil:
        return "tugas_PBO"

    
    
    perintah = f"""
    Tugas: Klasifikasikan teks dokumen berikut ke dalam SATU kategori yang paling relevan.

        Pilihan Kategori & Kata Kunci:
        - tugas_KCB : Kecerdasan Buatan, KCB, Machine Learning, AI, Fuzzy, Neural Network, Naive Bayes.
        - tugas_jarkom : Jaringan Komputer, Jarkom, Cisco, Routing, IP Address, Packet Tracer, Subnetting.
        - tugas_RPL : Rekayasa Perangkat Lunak, RPL, UML, Use Case, Class Diagram, Software Requirements, SDLC.
        - tugas_kuliah_pemrogramman_web : Web, HTML, CSS, PHP, Laravel, Livewire, JavaScript, UI/UX Web, PWeb.
        - Jurnal_Penelitian : Paper, Abstrak, Abstract, Jurnal, ISSN, Template Penulisan, Metodologi Penelitian.
        - Dokumen_Sertifikat : Sertifikat, Certificate, Transkrip Nilai, Surat Keterangan, Surat Pernyataan.
        - tugas_ADS : Analisis Desain dan Sistem, Flowchart sistem, system request.
        - tugas_PBO : Constructur, Asosiasi, Independensi, overriding method, inheritince dan lain sebagainya yang berhubungan dengan PBO
        - tugas
        - Dokumen_Lain : Jika tidak masuk ke kategori mana pun di atas.
       
        Aturan Strict: Balas HANYA dengan nama kategorinya saja (contoh: tugas_jarkom). Dilarang memberikan penjelasan/tanda baca lain.

        Teks Dokumen:
        {teks}
        """
    try:
        jawaban = client.chat.completions.create(
            messages=[
                {
                    "role":"user",
                    "content":perintah,
                }
            ],
            model="llama-3.1-8b-instant"
        )
        return jawaban.choices[0].message.content.strip() 
    
    except Exception as e:
        print(f"Server Sibuk/Error: {e}")
        return "Dokumen_Lain"

def mulai_bekerja():
    folder_awal = "./file_download"
    print("Sistem dinyalakan. Mengecek foler.....")

    if not os.path.exists(folder_awal):
        print(f"error: Folder {folder_awal} belum ada. Buat isi folder nya terlebih dahulu !!!")
        return

    file_ditemukan = False
    for nama_file in os.listdir(folder_awal):
        if nama_file.endswith(".pdf"):
            file_ditemukan = True
            lokasi_lengkap = os.path.join(folder_awal, nama_file)
            print(f"Menemukan: {nama_file}")

            isi_teks = baca_pdf(lokasi_lengkap)

      
            kategori = tanya_ai(isi_teks, nama_file)
            print(f"ini adalah: {kategori}")

            folder_tujuan = os.path.join(folder_awal, kategori)
            os.makedirs(folder_tujuan, exist_ok=True)

            file_pindahan = os.path.join(folder_tujuan, nama_file)
            shutil.move(lokasi_lengkap, file_pindahan)
            print("File berhasil dipindahkan :))) \n")
        

    if not file_ditemukan:
        print("Tidak ada file PDF di dalam folder tersebut.")

if __name__ == "__main__":
    mulai_bekerja()


