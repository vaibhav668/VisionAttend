def login():
    return {
        "access_token": "dummy_token_123", 
        "token_type": "bearer", 
        "user": {"id": 1, "email": "admin@example.com", "is_active": True}
    }

def logout():
    return {"message": "Successfully logged out"}

def get_current_user():
    return {"id": 1, "email": "admin@example.com", "is_active": True}

def change_password():
    return {"message": "Password changed successfully"}

def forgot_password():
    return {"message": "Password reset link sent to your email"}