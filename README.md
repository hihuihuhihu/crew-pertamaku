# Crew Pertamaku — Multi-Agent dari HP

Tim 2 agen [CrewAI](https://github.com/crewAIInc/crewAI) yang kerja bareng: satu jadi **Peneliti**, satu jadi **Penulis**. Otaknya pakai **Google Gemini** (paket gratis). Semua jalan di **GitHub Codespaces**, jadi bisa dicoba langsung dari HP — tanpa komputer.

## Cara pakai dari HP

1. **Ambil API key Gemini gratis**
   Buka [Google AI Studio](https://aistudio.google.com), login pakai akun Google, klik **Get API key** > **Create API key**. Simpan kuncinya, jangan dibagikan ke siapa pun.

2. **Buka Codespaces**
   Di repo ini, tekan tombol hijau **Code**, pilih tab **Codespaces**, lalu **Create codespace on main**. Tunggu sampai VS Code terbuka di browser.
   Akun GitHub gratis dapat **60 jam Codespaces per bulan** (mesin 2-core). Kalau selesai, stop codespace-nya supaya jamnya tidak habis.

3. **Install dan isi kunci**
   Di terminal bawah VS Code, jalankan:
   ```
   pip install -r requirements.txt
   ```
   Lalu buat file `.env` (salin dari `.env.example`) dan isi `GEMINI_API_KEY` dengan kunci kamu.

4. **Jalankan timnya**
   ```
   python main.py
   ```
   Kamu akan melihat dua agen kerja bergantian: Peneliti riset dulu, hasilnya dilempar ke Penulis buat diringkas.

## File-file

| File | Isi |
| --- | --- |
| `main.py` | Tim 2 agen: Peneliti + Penulis |
| `requirements.txt` | Dependensi Python |
| `.env.example` | Contoh isi file `.env` (tanpa kunci asli) |
| `.gitignore` | Menjaga `.env` tidak ikut ter-commit |

## Penting

Jangan pernah upload file `.env` ke GitHub — di dalamnya ada API key kamu.
