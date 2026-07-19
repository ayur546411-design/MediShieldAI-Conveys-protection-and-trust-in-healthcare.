## 🔍 Fake Medicine Detection Pipeline

```mermaid
flowchart LR
    A([👤 User]) --> B[📤 Upload Medicine Image]
    B --> C[🎯 YOLOv8<br/>Medicine Box Detection]
    C --> D[🔍 OCR<br/>EasyOCR / Tesseract]
    D --> E[📝 Extract Text<br/>Batch No, MRP, Expiry Date]
    E --> F[🗄️ Database Verification]
    F --> G[🤖 XGBoost Fraud Detection]
    G --> H[📈 Authenticity Score]
    H --> I{Decision}
    I -->|Genuine| J[✅ Original Medicine]
    I -->|Suspicious| K[❌ Fake Medicine]
```