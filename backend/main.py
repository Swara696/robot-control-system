from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Add CORS middleware to allow requests from the dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temporary storage
robot_data = []
current_command = {"command": None}

@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.post("/robot-data")
def receive_data(data: dict):
    robot_data.append(data)
    return {"status": "data received", "data": data}

@app.get("/robot-data")
def get_data():
    return {"data": robot_data}

@app.post("/command")
def send_command(cmd: dict):
    current_command["command"] = cmd
    return {"status": "success", "command": cmd, "message": "Command received and stored"}

@app.get("/command")
def get_command():
    return {"status": "success", "command": current_command.get("command")}