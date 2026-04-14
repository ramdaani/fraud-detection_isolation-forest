# Gunakan versi python yang stabil dan ringan
FROM python:3.9-slim

# Set folder kerja di dalam Docker
WORKDIR /project

# Copy file requirements dulu (agar build lebih cepat kalau ada cache)
COPY requirements.txt .

# Install semua library
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh isi folder proyek ke dalam Docker
COPY . .

# Jalankan FastAPI lewat uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]