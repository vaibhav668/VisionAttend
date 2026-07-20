def get_system_status():
    return {
        "camera_status": "Online",
        "ai_status": "Running",
        "database_status": "Connected"
    }

def get_current_student():
    return {
        "student_name": "Rahul Sharma",
        "college_id": "22CSE101",
        "branch": "CSE",
        "year": 3,
        "entry_time": "10:35 AM",
        "confidence": "98%"
    }

def get_recent_students():
    return [
        {
            "student_name": "Rahul Sharma",
            "time": "10:35 AM"
        },
        {
            "student_name": "Priya Singh",
            "time": "10:37 AM"
        }
    ]

def start_camera():
    return {"message": "Camera started successfully"}

def stop_camera():
    return {"message": "Camera stopped successfully"}