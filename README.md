# Sistem Rekomendasi Produk Kecantikan 💄

Ini adalah aplikasi web interaktif yang dibangun menggunakan Streamlit untuk memberikan rekomendasi produk kecantikan berdasarkan preferensi pengguna. Sistem ini menggunakan metode **Content-Based Filtering** dengan **TF-IDF** dan **Cosine Similarity** untuk menemukan produk yang paling relevan.

<!-- ![Contoh Tampilan Aplikasi](https://i.ibb.co/6PZ8q1V/app-demo.png) -->

## ✨ Fitur Utama

- **Rekomendasi Personal**: Memberikan saran produk berdasarkan jenis kulit yang dipilih pengguna.
- **Filter Lanjutan**: Pengguna dapat menyaring hasil berdasarkan:
  - Jenis Kulit (Berjerawat, Kering, Berminyak, dll.)
  - Sub Kategori Produk (Moisturizer, Serum, Sunscreen, dll.)
  - Brand Produk (Skintific, Wardah, Emina, dll.)
  - Rentang Harga (IDR)
  - Rating Minimum
- **Tampilan Visual Menarik**: Hasil rekomendasi ditampilkan dalam format kartu produk yang rapi dan informatif, lengkap dengan gambar, nama, harga, dan detail lainnya.
- **Dukungan Data Eksternal**: Memungkinkan pengguna untuk mengunggah dataset produk mereka sendiri dalam format CSV.
- **Data Internal**: Dilengkapi dengan dataset bawaan jika pengguna tidak mengunggah file.

## ⚙️ Cara Kerja Sistem Rekomendasi

Sistem ini bekerja dengan menganalisis konten atau atribut dari setiap produk. Berikut adalah alur kerjanya:

1.  **Penggabungan Fitur Teks**: Informasi teks dari setiap produk (seperti `jenis_kulit_kompatibel`, `sub_kategori`, `manfaat`, dan `klaim`) digabungkan menjadi satu teks besar.
2.  **Vektorisasi TF-IDF**: Teks gabungan tersebut diubah menjadi vektor numerik menggunakan `TfidfVectorizer`. TF-IDF (Term Frequency-Inverse Document Frequency) mengukur seberapa penting sebuah kata dalam deskripsi produk relatif terhadap keseluruhan data.
3.  **Cosine Similarity**: Setelah semua produk direpresentasikan sebagai vektor, sistem menghitung kemiripan antar produk menggunakan `Cosine Similarity`. Metrik ini mengukur "jarak" kosinus antara dua vektor, di mana skor yang mendekati 1 menandakan kemiripan yang sangat tinggi.
4.  **Pemeringkatan (Ranking)**: Produk yang kompatibel akan diurutkan berdasarkan skor kemiripan rata-rata dan rating produk untuk memberikan rekomendasi yang paling relevan di urutan teratas.

## 🚀 Tumpukan Teknologi (Tech Stack)

- **Bahasa**: Python 3.9+
- **Framework Aplikasi Web**: Streamlit
- **Analisis Data**: Pandas, NumPy
- **Machine Learning**: Scikit-learn

## 📦 Instalasi dan Penggunaan

Untuk menjalankan aplikasi ini di komputer lokal Anda, ikuti langkah-langkah berikut:

### 1. Persiapan Lingkungan

Pastikan Anda sudah menginstal Python. Sangat disarankan untuk menggunakan _virtual environment_.

```bash
# Buat virtual environment
python -m venv venv

# Aktifkan (di Windows)
venv\Scripts\activate
```

5. Instal Kebutuhan (Dependencies)
   Buat file bernama requirements.txt di dalam direktori proyek Anda, lalu salin konten di bawah ini ke dalamnya:

   streamlit
   pandas
   numpy
   scikit-learn

Kemudian, instal semua library yang dibutuhkan dengan satu perintah:
pip install -r requirements.txt

6. Jalankan Aplikasi
   Setelah semua dependensi terinstal, jalankan aplikasi menggunakan perintah berikut di terminal Anda:

<!-- streamlit run app.py -->

python -m streamlit run app.py
