## 🏗️ Model Pipeline

```text
        📷 Medicine Image
               │
               ▼
🎯 YOLO detects Medicine Box
               │
               ▼
🔍 OCR extracts Text
               │
               ▼
🧠 EfficientNet Feature Extractor
               │
               ▼
📄 Metadata Extraction
(Batch No, MRP, Expiry Date)
               │
               ▼
🤖 XGBoost Fraud Detection Model
               │
               ▼
✅ Authenticity Score
               │
               ▼
🚨 Fake Probability
```
