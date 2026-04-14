# 💳 Unsupervised Financial Fraud Detection System
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)

Sistem deteksi penipuan transaksi kartu kredit menggunakan pendekatan **Unsupervised Learning**. Berbeda dengan model tradisional yang membutuhkan data label, sistem ini menggunakan algoritma **Isolation Forest** untuk mendeteksi anomali/pola penipuan baru yang belum pernah terlihat sebelumnya (Zero-day fraud).
Sistem ini mampu memproses data transaksi mentah dan memberikan label 'Suspicious' atau 'Normal' dalam waktu di bawah 20ms melalui endpoint API yang ter-kontainerisasi.

## 🚀 Key Features
- **Anomaly Detection:** Menggunakan Isolation Forest untuk mengidentifikasi transaksi yang menyimpang dari pola normal.
- **Production Ready:** Dibungkus dengan FastAPI untuk latensi rendah.
- **Containerized:** Siap dideploy di mana saja menggunakan Docker.
- **Pre-processed Pipeline:** Termasuk standarisasi data otomatis untuk fitur transaksi.

## 📁 Project Structure
```text
fraud-detection-project/
├── app/
│   └── main.py             # FastAPI logic & API endpoints
├── models/
│   ├── fraud_model.pkl      # Trained Isolation Forest model
│   └── scaler.pkl           # StandardScaler artifact
├── notebooks/
│   └── Research.ipynb       # Exploratory Data Analysis & Training
├── Dockerfile               # Containerization config
└── requirements.txt         # Dependency list

Dataset: Dataset tidak disertakan dalam repository ini karena batasan ukuran file GitHub (>100MB). 
Anda dapat mengunduh dataset asli di Kaggle - Credit Card Fraud Detection. 
Letakkan file creditcard.csv di dalam folder data/ sebelum menjalankan notebook.

##🛠️ Installation & Setup
Using Docker (Recommended)
Pastikan Docker Desktop sudah aktif, lalu jalankan:

Build Image:

docker build -t fraud-detection-api .
Run Container:

docker run -d -p 8000:8000 --name fraud-engine fraud-detection-api
Local Development
Install dependencies:

pip install -r requirements.txt
Run server:

uvicorn app.main:app --reload

##📋 API Documentation
Setelah server berjalan, akses dokumentasi interaktif di:
👉 http://localhost:8000/docs

Example Request Payload
JSON
{
  "V1": -1.3598, "V2": -0.0727, ..., "Amount": 149.62
}

##📊 Model Evaluation
Karena menggunakan metode Unsupervised, model ini dievaluasi berdasarkan kemampuannya mengisolasi titik data langka.

Algorithm: Isolation Forest

Contamination: 0.17% (Berdasarkan distribusi anomali industri perbankan)

Deployment: FastAPI dengan Uvicorn server.

##📧 Contact
[Fauzi Ramdani][email:ramdanifauzi26@gmail.com]