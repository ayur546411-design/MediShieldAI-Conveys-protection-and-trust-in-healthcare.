## 🔐 Medicine Verification Pipeline

```mermaid
flowchart LR
    A[📱 Scan QR Code] --> B[🏭 Manufacturer Database]
    B --> C[⛓️ Blockchain Verification]
    C --> D{Result}
    D -->|Genuine| E[✅ Genuine Medicine]
    D -->|Fake| F[❌ Counterfeit Medicine]
```