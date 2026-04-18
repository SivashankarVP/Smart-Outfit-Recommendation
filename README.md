# 👗 StyleFit AI - Smart Outfit Recommendation System

<p align="center"> 
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=28&pause=1000&color=6366f1&center=true&vCenter=true&width=800&lines=AI+Fashion+Assistant;Computer+Vision+Body+Analysis;Smart+Skin+Tone+Detection;Built+with+MediaPipe+%26+Django" /> 
</p>

![StyleFit AI Banner](stylefit_ai_banner_1776505056903.png)

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2-green.svg)](https://www.djangoproject.com/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-cyan.svg)](https://google.github.io/mediapipe/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Latest-orange.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**StyleFit AI** is a cutting-edge, AI-powered outfit recommendation system built with **Django**. It leverages advanced computer vision via **MediaPipe** and **OpenCV** to analyze body measurements and skin tones, providing users with personalized size and style recommendations in real-time.


---

## ✨ Key Features

-   🤖 **AI Body Analysis**: Precise body measurement extraction using MediaPipe pose estimation.
-   🎨 **Skin Tone Detection**: Smart skin tone analysis to recommend colors that look best on you.
-   📏 **Smart Sizing**: Automatic size calculation based on unique body dimensions.
-   👔 **Style Recommendations**: Curated clothing suggestions matched to your style profile.
-   📸 **Camera & Upload Support**: Works with both live video and photo uploads.
-   📱 **Modern UI/UX**: A sleek, responsive interface designed for both desktop and mobile.
-   🚀 **Production Ready**: Configured for deployment with Gunicorn and security best practices.

---

## 🛠️ Tech Stack

-   **Backend**: [Django](https://www.djangoproject.com/)
-   **AI/ML**: [MediaPipe](https://google.github.io/mediapipe/), [OpenCV](https://opencv.org/)
-   **Data Processing**: [NumPy](https://numpy.org/)
-   **Frontend**: HTML5, Vanilla CSS3, JavaScript (ES6+), Bootstrap 5
-   **Database**: SQLite (Default), PostgreSQL ready

---

## 📂 Project Structure

```bash
aifitter/
├── aifitter/          # Project core settings & URL routing
├── core/              # Shared utilities and core logic
├── fitter/            # Main AI processing & recommendation app
├── stylefit/          # Styling and layout management
├── templates/         # Global HTML templates
├── manage.py          # Django CLI
└── requirements.txt   # Project dependencies
```

---

## 🚀 Getting Started

### Prerequisites

-   Python 3.8 or higher
-   pip (Python package manager)

### Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/SivashankarVP/Smart-Outfit-Recommendation.git
    cd aifitter
    ```

2.  **Set up Virtual Environment**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Database Setup**
    ```bash
    python manage.py migrate
    ```

5.  **Run Development Server**
    ```bash
    python manage.py runserver
    ```

Visit `http://127.0.0.1:8000` in your browser!

---

## 🔧 Configuration

For production environments, ensure you set the following environment variables:
- `SECRET_KEY`: Your unique Django secret key.
- `DEBUG`: Set to `False`.
- `ALLOWED_HOSTS`: Your domain name.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<p align="center">
  Developed with ❤️ by <b>Sivashankar V P</b> for the future of Fashion AI
</p>
