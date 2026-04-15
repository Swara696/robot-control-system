 Web-Based Robot Control using ROS2 + FastAPI

 📌 Overview

This project implements a real-time robot control system using a web dashboard, FastAPI backend, and ROS2 node.
It enables users to send movement commands (Forward, Left, Right, Stop, etc.) from a browser to a ROS2 robot node via REST APIs.

---

 🧠 Architecture

UI (HTML Dashboard) → FastAPI Backend → ROS2 Node → Robot Actions

---

 ⚙️ Tech Stack

* ROS2
* Python
* FastAPI
* HTML, CSS, JavaScript
* REST APIs
* Docker (for containerization)

---

 🚀 Features

* 🌐 Real-time robot control via browser
* 🔗 REST API communication
* 🤖 ROS2 node integration
* ⚡ Lightweight & modular architecture
* 📦 Dockerized backend for portability

---

 📂 Project Structure

robot_control_project/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── my_robot_pkg/
│   ├── my_node.py
│   └── ROS2 package files
│
├── robot_dashboard.html
└── README.md

---

 ▶️ How to Run

 1️⃣ Start Backend (FastAPI)

cd backend

Create virtual environment

python3 -m venv venv

 Activate environment

source venv/bin/activate      # Linux / WSL

# OR

venv\Scripts\activate         # Windows

# Install dependencies

pip install -r requirements.txt

# Run FastAPI server

python3 -m uvicorn main:app --reload

👉 Open API docs:
http://127.0.0.1:8000/docs

---
 2️⃣ Run ROS2 Node

cd ~/ros2_ws
source install/setup.bash

ros2 run my_robot_pkg my_node

---

 3️⃣ Open Dashboard

Option 1:
Open robot_dashboard.html directly

Option 2 (Recommended):
Use VS Code Live Server

👉 http://localhost:5500/robot_dashboard.html

---

 🔗 API Endpoint

POST /command

### Example Request:

{
"command": {
"action": "move_forward"
}
}

---

# 🐳 Docker (Optional)

Build image:
docker build -t robot-backend .

Run container:
docker run -p 8000:8000 robot-backend

---

## 🧪 Future Improvements

* 🔁 WebSocket-based real-time communication
* 🤖 Gazebo simulation integration
* 📡 ROS2 topic visualization
* 📱 Mobile responsive dashboard
* 🧠 Autonomous navigation / AI integration

---

## 👩‍💻 Author

Built as part of robotics + backend integration learning and experimentation 🚀
