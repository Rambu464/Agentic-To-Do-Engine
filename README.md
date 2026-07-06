# AI Calendar Assistant (Agentic To-Do Engine)

Aplikasi manajemen jadwal pintar yang memanfaatkan konsep **Agentic AI** untuk memproses instruksi dalam bahasa natural (*Natural Language Processing*) menjadi data kalender terstruktur secara otomatis. Pengguna cukup memberikan perintah teks bebas, dan Agen AI (**June**) akan memecah tugas, mengonversi waktu relatif menjadi tanggal absolut, serta memberikan rekomendasi taktis waktu pengerjaan tugas sebelum tenggat waktu (*deadline*).

## Tech Stack

Proyek ini dibangun menggunakan arsitektur *client-server* sederhana yang efisien dan responsif:

* **Backend Engine:**
    * **Python 3.11** - Bahasa pemrograman utama untuk pemrosesan logika backend.
    * **FastAPI** - Framework web berkinerja tinggi untuk membangun REST API yang cepat.
    * **Uvicorn** - Server ASGI untuk menjalankan aplikasi FastAPI.
    * **HTTPX** - Library HTTP client asinkronus untuk berkomunikasi dengan local AI engine.
* **AI Engine:**
    * **Ollama** - Alat untuk menjalankan model bahasa besar (LLM) secara lokal di mesin pengguna.
    * **qwen_slm** - Model bahasa lokal yang dikustomisasi untuk ekstrasi multi-intent dan pemetaan data terstruktur (JSON).
* **Frontend Client:**
    * **HTML5 & CSS Grid** - Antarmuka berbasis web untuk menampilkan layout kalender dinamis.
    * **Vanilla JavaScript (Fetch API)** - Menangani komunikasi asinkronus dengan REST API backend tanpa memerlukan library tambahan.

## Cara Menjalankan Proyek

Pastikan semua dependensi dan aplikasi pendukung telah siap, lalu ikuti langkah-langkah berikut untuk mendemokan sistem:

### Langkah 1: Jalankan Local AI Engine (Ollama)
1. Buka Terminal atau Command Prompt baru.
2. Jalankan model spesifik proyek menggunakan perintah:
   ```bash
   ollama run qwen_slm
### Langkah 2: Jalankan Server Backend (FastAPI)
1. Buka Terminal atau Command Prompt baru, lalu arahkan ke direktori proyek tempat file main.py berada.
2. Instal pustaka Python yang diperlukan:

   ```bash
   pip install fastapi uvicorn httpx pydantic
3. Jalankan server FastAPI dengan perintah:

   ```bash
   uvicorn main:app --reload
4. Pastikan server berhasil berjalan dengan indikasi pesan Uvicorn running on http://127.0.0.1:8000

### Langkah 3: Jalankan Frontend (Web Client)
1. Buka file index.html langsung menggunakan browser (Chrome, Edge, Firefox, dll).
2. Tulis instruksi berupa penjadwalan atau deadline
3. Klik Kirim ke Kalender untuk melihat Agen AI memproses dan memetakan jadwal secara otomatis.