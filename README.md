Age and Gender Detection System

A simple real-time Age and Gender Detection System built using Python, OpenCV, Computer Vision, and AI concepts.

This project detects human faces using a webcam and predicts:

- Age Group
- Gender

It is designed as a Diploma Mini Project / AI & Computer Vision Project.

---

Features

✅ Real-time webcam detection
✅ Face detection using OpenCV
✅ Age group prediction
✅ Gender prediction
✅ Real-time bounding box around face
✅ Beginner-friendly project
✅ Simple and lightweight system

---

Technologies Used

- Python 3
- OpenCV
- NumPy
- Computer Vision
- TensorFlow
- cvlib

---

Project Structure

age_gender_project/
│
├── models/
│   ├── age_deploy.prototxt
│   ├── age_net.caffemodel
│   ├── gender_deploy.prototxt
│   ├── gender_net.caffemodel
│   ├── opencv_face_detector.pbtxt
│   └── opencv_face_detector_uint8.pb
│
├── app.py
├── download_models.py
├── requirements.txt
└── README.md

---

Installation

Step 1: Clone Repository

git clone https://github.com/VardhanReddy024/age-gender-detection-system.git

Step 2: Open Project Folder

cd age-gender-detection-system

Step 3: Install Required Libraries

pip install -r requirements.txt

---

How to Run the Project

Run the application:

python app.py

The webcam will open and start detecting:

- Face
- Gender
- Age Group

Press Q to close the camera.

---

Output

The system shows:

- Face Detection Box
- Predicted Gender
- Predicted Age Range

Example:

Male, 16-25
Female, 26-35

---

Applications

- Smart Surveillance
- Human Analytics
- Demographic Analysis
- AI-based Camera Systems
- Face Analysis

---

Future Improvements

- Improve prediction accuracy
- Add image upload support
- Add video upload support
- Improve UI design
- Deploy using Streamlit

---

Author

R.VARDHAN KUMAR REDDY 
Data Analyst | AI & Python Enthusiast

GitHub:
https://github.com/VardhanReddy024

---

License

This project is developed for educational and learning purposes.
