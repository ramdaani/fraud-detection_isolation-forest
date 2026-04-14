from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import os
import uvicorn

# 1. Setup Path (Agar kodingan tahu posisi file .pkl)
# Kita cari lokasi folder 'models' relatif terhadap file main.py ini
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'fraud_model_unsupervised.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'models', 'scaler_fraud.pkl')

# 2. Inisialisasi FastAPI
app = FastAPI(
    title="Financial Fraud Detection API",
    description="API Unsupervised Learning untuk mendeteksi transaksi mencurigakan",
    version="1.0.0"
)

# 3. Load Model & Scaler
try:
    if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
        model = joblib.load(MODEL_PATH)
        scaler = joblib.load(SCALER_PATH)
        print("✅ Success: Model & Scaler loaded successfully.")
    else:
        print(f"❌ Error: Files not found at {MODEL_PATH}")
except Exception as e:
    print(f"❌ Error loading artifacts: {e}")

# 4. Skema Data Input (V1-V28 dan Amount)
class TransactionData(BaseModel):
    V1: float; V2: float; V3: float; V4: float; V5: float
    V6: float; V7: float; V8: float; V9: float; V10: float
    V11: float; V12: float; V13: float; V14: float; V15: float
    V16: float; V17: float; V18: float; V19: float; V20: float
    V21: float; V22: float; V23: float; V24: float; V25: float
    V26: float; V27: float; V28: float
    Amount: float

# 5. Endpoint Prediksi
@app.post("/predict")
def predict(data: TransactionData):
    # Ubah input menjadi DataFrame
    df_input = pd.DataFrame([data.dict()])
    
    # Preprocessing: Scale kolom Amount saja
    # Pastikan urutan kolom sesuai dengan saat training di Colab
    df_input['scaled_amount'] = scaler.transform([[data.Amount]])
    
    # Hapus kolom Amount asli (karena saat training kita drop kolom ini)
    X_final = df_input.drop(['Amount'], axis=1)
    
    # Prediksi (1 = Normal, -1 = Anomali)
    prediction = model.predict(X_final)
    
    # Output Logic
    is_fraud = True if prediction[0] == -1 else False
    status = "SUSPICIOUS / FRAUD" if is_fraud else "NORMAL"
    
    return {
        "status": status,
        "is_fraud": is_fraud,
        "prediction_code": int(prediction[0]),
        "message": "Transaction analysis completed by Isolation Forest Engine."
    }

@app.get("/")
def index():
    return {"message": "Fraud Detection API is Online. Go to /docs for Swagger UI."}

# 6. Menjalankan Server
if __name__ == "__main__":
    # Jalankan server di port 8000
    uvicorn.run(app, host="127.0.0.1", port=8000)