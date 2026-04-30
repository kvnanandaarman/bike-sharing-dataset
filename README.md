# 🚲 Bike Sharing Data Analysis Dashboard

## 📌 Deskripsi Proyek

Proyek ini bertujuan untuk menganalisis pola penggunaan sepeda menggunakan **Bike Sharing Dataset (2011–2012)**.

Analisis dilakukan untuk memahami:

* Pengaruh kondisi cuaca terhadap jumlah penyewaan sepeda
* Pola penggunaan berdasarkan waktu (hari & bulan)
* Perbedaan penggunaan antara tipe pengguna

Hasil analisis divisualisasikan dalam bentuk **dashboard interaktif menggunakan Streamlit**.

---

## 👤 Informasi

* **Nama:** Kevin Ananda Arman
* **Email:** [cdcc200d6y1004@student.devacademy.id](mailto:cdcc200d6y1004@student.devacademy.id)
* **ID Dicoding:** CDCC200D6Y
* **GitHub:** https://github.com/kvnarman

---

## 📊 Pertanyaan Bisnis

1. Bagaimana pengaruh suhu terhadap jumlah penyewaan sepeda?
2. Bagaimana pengaruh kelembapan terhadap jumlah penyewaan sepeda?
3. Bagaimana pola penyewaan sepeda berdasarkan waktu (hari dan bulan)?
4. Bagaimana perbedaan kontribusi antara pengguna kasual dan pengguna terdaftar?

---

## 🎯 Tujuan Analisis

* Mengidentifikasi pola penggunaan sepeda
* Menganalisis pengaruh faktor lingkungan terhadap penyewaan
* Mengetahui waktu dengan tingkat penyewaan tertinggi
* Membandingkan perilaku pengguna kasual dan terdaftar

---

## 🛠️ Tools & Libraries

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly
* Streamlit

---

## 📁 Struktur Direktori

```
submission/
├── dashboard/
│   ├── dashboard.py
│   └── day.csv
├── data/
│   └── day.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

---

## 🚀 Panduan Menjalankan Aplikasi

### 1. Setup Virtual Environment

#### (a) Menggunakan venv

```bash
python -m venv venv

# Windows
venv\Scripts\activate  

# Mac/Linux
source venv/bin/activate  

pip install -r requirements.txt
```

### 2. Menjalankan Dashboard

```bash
cd dashboard
streamlit run dashboard.py
```

Aplikasi akan berjalan di:
http://localhost:8501

---

## 📌 Insight

* Suhu memiliki hubungan positif terhadap jumlah penyewaan sepeda
* Kelembapan memiliki pengaruh negatif terhadap penyewaan
* Penyewaan lebih tinggi pada hari kerja dibandingkan hari libur
* Pengguna terdaftar mendominasi penggunaan layanan

---

## ✨ Author

Kevin Ananda Arman
