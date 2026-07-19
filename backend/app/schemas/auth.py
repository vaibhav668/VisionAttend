from pydantic import BaseModel

class LoginRequest(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    is_active: bool

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse