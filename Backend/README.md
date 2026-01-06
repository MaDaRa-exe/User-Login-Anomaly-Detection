# User Login Time Anomaly Detection System 

A security-focused web project that detects unusual user login times using a Python-based anomaly detection model and a frontend authentication interface.

This project combines frontend authentication, a Python backend API, and machine learning (Isolation Forest) to identify suspicious login behavior based on time patterns.

---

##  Features

- User signup and login interface
- Python backend API using Flask
- Login time tracking per user
- Machine learning–based anomaly detection
- Flags suspicious login hours
- Frontend hosted with GitHub Pages
- Backend runs locally for demo/testing

---

##  Tech Stack

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- GitHub Pages (hosting)

### Backend
- Python 3
- Flask
- scikit-learn
- NumPy
- JSON-based storage

---

##  Project Structure

```text
user-login-anomaly-detector/
├── backend/
│   ├── app.py
│   ├── anomaly_detector.py
│   ├── database.py
│   ├── requirements.txt
│   └── venv/
│
├── frontend/
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── script.js
│   └── style.css
│
└── README.md

How to Run the Project (Kali Linux) 

 Backend (Python API)
cd backend
source venv/bin/activate
python app.py


Runs at:

http://127.0.0.1:5000

 Frontend (Local Server)
cd frontend
python3 -m http.server 8000

Open:
http://localhost:8000/login.html


Notes

This project demonstrates the integration of security concepts, machine learning, and web development in a practical, portfolio-ready system