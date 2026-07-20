<div align="center">

# 💊 MediShield AI
### AI-Powered Counterfeit Medicine Detection & Authentication System

<p align="center">
  <img src="assets/banner.png" alt="MediShield AI Banner" width="100%">
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi">
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react">
  <img src="https://img.shields.io/badge/PyTorch-AI-red?style=for-the-badge&logo=pytorch">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge">
</p>

**Detect • Verify • Protect**

</div>

---

# 📖 About

**MediShield AI** is an AI-powered counterfeit medicine detection and authentication platform that helps identify fake or tampered medicines using Computer Vision, OCR, and Machine Learning.

The system analyzes medicine packaging, extracts critical information such as brand name, batch number, manufacturing and expiry dates, and verifies QR/barcode information against trusted databases. It then generates an authenticity score along with reasons for any detected inconsistencies.

---

# ✨ Features

- 💊 Counterfeit Medicine Detection
- 📷 Medicine Image Analysis
- 🔍 OCR-based Text Extraction
- 🏷️ Batch Number Verification
- 📅 Manufacturing & Expiry Date Validation
- 📦 QR/Barcode Verification
- 🤖 AI-based Authenticity Prediction
- 📊 Authenticity Score Dashboard
- 📱 Responsive Web Interface
- ☁️ Cloud Ready Deployment

---

# 🖼️ Application Preview

<table>
<tr>
<td align="center">

### 🏠 Home

<img src="assets/home.png" width="300">

</td>

<td align="center">

### 📷 Scan Medicine

<img src="assets/scan.png" width="300">

</td>
</tr>

<tr>
<td align="center">

### 📊 Detection Result

<img src="assets/analysis.png" width="300">

</td>

<td align="center">

### 📈 Dashboard

<img src="assets/dashboardd.png" width="300">

</td>
</tr>

<td align="center">

### Output Preprocessing(ML Model 1 OpenCV)

<img src="./backend/output_image/read_image_output.jpg" width="300">
<img src="./backend/output_image/resized_output.jpg" width="300">


</td>

<td align="center">

### Output OCR(ML Model 2 EasyOCR)

<img src="./backend/sample_image/medicine_result.jpg" width="300">



</td>
</table>

---

# 🧠 AI Workflow

```text
Medicine Image
        │
        ▼
 Object Detection (YOLO)
        │
        ▼
 OCR Extraction
        │
        ▼
 Information Verification
        │
        ▼
 Feature Extraction
        │
        ▼
 ML Prediction
        │
        ▼
 Authenticity Score
        │
        ▼
 Genuine / Counterfeit
```

---

# 🏗️ Tech Stack

## Frontend

- React.js
- Tailwind CSS
- Axios

## Backend

- FastAPI
- Python

## AI / Machine Learning

- PyTorch
- OpenCV
- EasyOCR
- YOLO
- Scikit-learn
- NumPy
- Pandas

## Database

- MongoDB

---

# 📂 Project Structure

```text
MediShield-AI/
│
├── frontend/
├── backend/
├── model/
├── datasets/
├── assets/
│   ├── banner.png
│   ├── home.png
│   ├── scan.png
│   ├── result.png
│   └── dashboard.png
│
├── README.md
└── requirements.txt
```

---

# 🚀 Installation

Clone Repository

```bash
git clone https://github.com/ayur546411-design/MediShield-AI.git
```

Go to Project

```bash
cd MediShield-AI
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Backend

```bash
uvicorn main:app --reload
```

Run Frontend

```bash
npm install
npm run dev
```

---

# 📊 AI Detection Parameters

- Brand Name
- Manufacturer
- Batch Number
- Manufacturing Date
- Expiry Date
- QR Code
- Barcode
- Packaging Similarity
- Logo Detection
- Font Consistency

---

# 📈 Sample Prediction

| Parameter | Result |
|-----------|--------|
| Brand | ✅ Verified |
| Batch Number | ✅ Found |
| QR Code | ✅ Valid |
| Expiry Date | ✅ Valid |
| Packaging Match | 98.5% |
| Authenticity Score | 97.8% |

### Final Prediction

```text
✅ GENUINE MEDICINE
Confidence : 97.8%
```

---

# 🎯 Future Scope

- Mobile Application
- Blockchain-based Drug Verification
- Government Drug Database Integration
- Real-time Pharmacy Authentication
- Supply Chain Tracking
- Offline Detection
- Multi-language Support

---

# 🤝 Contributing

Contributions are always welcome!

Fork the repository

Create your feature branch

Commit your changes

Push to the branch

Create a Pull Request

---

# ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub!

---

<div align="center">

## 💙 Built with AI for a Safer Healthcare Future

### MediShield AI

**Detect • Verify • Protect**

</div>
