import re
from utils.database import read_json, write_json, hash_password
from datetime import datetime

EMAIL_REGEX = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

def validate_email(email: str) -> bool:
    """Validate email using regex."""
    if not email or not isinstance(email, str):
        return False
    return re.match(EMAIL_REGEX, email.strip()) is not None

def validate_password(password: str) -> tuple[bool, str]:
    """Validate password strength."""
    if not password or len(password) < 6:
        return False, "Password must be at least 6 characters long."
    return True, "Valid"

def register_user(full_name, student_id, email, mobile, department, year, password, confirm_password):
    """Registers a new user after validation."""
    if not full_name or not student_id or not email or not password:
        return False, "All required fields must be filled."
    
    if not validate_email(email):
        return False, "Invalid email format."
        
    is_valid_pwd, msg = validate_password(password)
    if not is_valid_pwd:
        return False, msg
        
    if password != confirm_password:
        return False, "Passwords do not match."
        
    users = read_json("users.json")
    
    # Check for duplicate email or student_id
    for user in users:
        if user.get("email", "").lower() == email.strip().lower():
            return False, "An account with this email already exists."
        if user.get("student_id", "").strip().upper() == student_id.strip().upper():
            return False, "A user with this Student ID already exists."
            
    hashed_pwd = hash_password(password)
    new_user = {
        "full_name": full_name.strip(),
        "student_id": student_id.strip().upper(),
        "email": email.strip().lower(),
        "mobile": mobile.strip(),
        "department": department,
        "year": year,
        "password": hashed_pwd,
        "role": "Student",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    users.append(new_user)
    if write_json("users.json", users):
        return True, "Registration successful! You can now log in."
    else:
        return False, "Failed to save user data. Please try again."

def authenticate_user(email, password):
    """Authenticates a user with email and password."""
    if not email or not password:
        return None, "Please enter both email and password."
        
    users = read_json("users.json")
    hashed_pwd = hash_password(password)
    
    for user in users:
        if user.get("email", "").lower() == email.strip().lower() and user.get("password") == hashed_pwd:
            return user, "Success"
            
    return None, "Invalid email or password."
