# 🤖 Agentic AI Planner with Gemini

Project ini mendemonstrasikan implementasi **Agentic AI** menggunakan strategi **Plan-and-Execute** melalui **LangChain** dan model **Google Gemini**.

## ✨ Fitur Utama
- **Planning Logic**: Agent akan memecah instruksi kompleks menjadi langkah-langkah terpisah sebelum mengeksekusinya.
- **Execution Engine**: Setiap langkah dijalankan menggunakan tool yang sesuai.
- **Re-planning**: Secara otomatis menyesuaikan rencana jika ada perubahan atau kendala.
- **Modern UI**: Antarmuka berbasis Streamlit dengan desain premium.
- **Powered by Gemini**: Menggunakan model `gemini-1.5-flash` untuk pemrosesan yang cepat dan cerdas.

## 🛠️ Persiapan

1. **Clone Repository (Optional)**
   ```bash
   git clone <repository-url>
   cd agentic-ai-sample
   ```

2. **Setup Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Konfigurasi Environment**
   - Salin `.env.example` ke `.env`:
     ```bash
     cp .env.example .env
     ```
   - Masukkan `GOOGLE_API_KEY` Anda di file `.env`.

## 🚀 Cara Menjalankan

### 1. Menjalankan via CLI
```bash
python3 main.py
```

### 2. Menjalankan via Web UI (Streamlit)
```bash
streamlit run app.py
```

## 🧰 Tools yang Tersedia
- `multiply`: Perkalian angka.
- `add`: Penjumlahan angka.
- `get_word_length`: Menghitung panjang kata.

## 📝 Contoh Query
> "Hitung hasil dari (15 * 24) + 100, lalu beri tahu saya ada berapa huruf dalam kata 'Indonesia' dan jumlahkan kedua hasil tersebut."

Proyek ini dirancang untuk menunjukkan bagaimana LLM dapat bertindak sebagai 'otak' yang mengatur tools untuk menyelesaikan tugas multi-step.