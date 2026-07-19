## 🧠 CNN Classification Pipeline

```mermaid
flowchart LR
    A[💊 Medicine Image] --> B[🧠 Convolutional Neural Network (CNN)]
    B --> C{Classification}
    C -->|Original| D[✅ Genuine Medicine]
    C -->|Counterfeit| E[❌ Fake Medicine]
```