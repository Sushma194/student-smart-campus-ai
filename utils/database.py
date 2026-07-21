import json
import os
import hashlib
from datetime import datetime

DB_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "database")

def get_file_path(filename):
    """Returns absolute path for a database JSON file."""
    if not os.path.exists(DB_DIR):
        os.makedirs(DB_DIR, exist_ok=True)
    return os.path.join(DB_DIR, filename)

def hash_password(password: str) -> str:
    """Securely hash password using SHA-256 with a salt."""
    salt = "smart_campus_salt_2026"
    return hashlib.sha256((password + salt).encode('utf-8')).hexdigest()

def get_initial_data():
    """Provides complete initial sample data for first-time app launch."""
    hashed_admin_pwd = hash_password("Admin@123")
    hashed_student_pwd = hash_password("Student@123")
    
    return {
        "users.json": [
            {
                "full_name": "Admin Officer",
                "student_id": "ADM001",
                "email": "admin@campus.edu",
                "mobile": "+19876543210",
                "department": "Computer Science",
                "year": "Faculty / Staff",
                "password": hashed_admin_pwd,
                "role": "Admin",
                "created_at": "2026-01-10 09:00:00"
            },
            {
                "full_name": "Alex Morgan",
                "student_id": "STU1001",
                "email": "alex.morgan@campus.edu",
                "mobile": "+19876543211",
                "department": "Computer Science",
                "year": "3rd Year",
                "password": hashed_student_pwd,
                "role": "Student",
                "created_at": "2026-01-12 10:15:00"
            }
        ],
        "students.json": [
            {
                "student_id": "STU1001",
                "name": "Alex Morgan",
                "email": "alex.morgan@campus.edu",
                "phone": "+19876543211",
                "department": "Computer Science",
                "year": "3rd Year",
                "attendance": 92.5,
                "cgpa": 3.85,
                "registered_date": "2026-01-12"
            },
            {
                "student_id": "STU1002",
                "name": "Sophia Chen",
                "email": "sophia.chen@campus.edu",
                "phone": "+19876543212",
                "department": "Data Science",
                "year": "2nd Year",
                "attendance": 88.0,
                "cgpa": 3.91,
                "registered_date": "2026-01-15"
            },
            {
                "student_id": "STU1003",
                "name": "Marcus Johnson",
                "email": "marcus.j@campus.edu",
                "phone": "+19876543213",
                "department": "Electronics",
                "year": "4th Year",
                "attendance": 95.0,
                "cgpa": 3.72,
                "registered_date": "2026-02-01"
            },
            {
                "student_id": "STU1004",
                "name": "Emily Watson",
                "email": "emily.w@campus.edu",
                "phone": "+19876543214",
                "department": "Mechanical",
                "year": "1st Year",
                "attendance": 81.5,
                "cgpa": 3.40,
                "registered_date": "2026-02-10"
            },
            {
                "student_id": "STU1005",
                "name": "David Miller",
                "email": "david.m@campus.edu",
                "phone": "+19876543215",
                "department": "Civil Engineering",
                "year": "3rd Year",
                "attendance": 78.0,
                "cgpa": 3.25,
                "registered_date": "2026-03-05"
            },
            {
                "student_id": "STU1006",
                "name": "Aarav Sharma",
                "email": "aarav.s@campus.edu",
                "phone": "+19876543216",
                "department": "Computer Science",
                "year": "2nd Year",
                "attendance": 96.0,
                "cgpa": 3.98,
                "registered_date": "2026-03-20"
            },
            {
                "student_id": "STU1007",
                "name": "Isabella Garcia",
                "email": "isabella.g@campus.edu",
                "phone": "+19876543217",
                "department": "Data Science",
                "year": "4th Year",
                "attendance": 90.0,
                "cgpa": 3.65,
                "registered_date": "2026-04-02"
            },
            {
                "student_id": "STU1008",
                "name": "Liam O'Connor",
                "email": "liam.o@campus.edu",
                "phone": "+19876543218",
                "department": "Electrical",
                "year": "1st Year",
                "attendance": 85.0,
                "cgpa": 3.55,
                "registered_date": "2026-04-18"
            }
        ],
        "announcements.json": [
            {
                "id": 1,
                "title": "Annual AI & Robotics Hackathon 2026",
                "description": "Join the 48-hour campus hackathon! Cash prizes up to $5,000 for top innovative solutions.",
                "date": "2026-07-25",
                "posted_by": "Dean of Student Affairs"
            },
            {
                "id": 2,
                "title": "Campus Placement Drive - Tech Giants",
                "description": "Top tech companies visiting campus for internship & full-time recruitment for 3rd & 4th year students.",
                "date": "2026-07-30",
                "posted_by": "Career Guidance Cell"
            },
            {
                "id": 3,
                "title": "Annual Sports & Cultural Meet",
                "description": "Registrations open for intra-university football, basketball, chess, and music competitions.",
                "date": "2026-08-05",
                "posted_by": "Sports Council"
            }
        ],
        "notices.json": [
            {
                "id": 1,
                "title": "Mid-Semester Examination Schedule Released",
                "content": "The mid-semester examination timetable is now available on the official portal. Exams begin Aug 10.",
                "date": "2026-07-20",
                "priority": "High"
            },
            {
                "id": 2,
                "title": "Library Extended Hours for Exam Preparation",
                "content": "Central Library will remain open 24/7 starting Aug 1st to support students preparing for finals.",
                "date": "2026-07-18",
                "priority": "Medium"
            },
            {
                "id": 3,
                "title": "Campus Wi-Fi Maintenance Notice",
                "content": "Scheduled Wi-Fi upgrades on Saturday 2:00 AM - 5:00 AM. Internet access may be intermittently disrupted.",
                "date": "2026-07-15",
                "priority": "Low"
            }
        ],
        "history.json": [
            {
                "timestamp": "2026-07-21 09:00:00",
                "user": "System Admin",
                "action": "System Boot",
                "description": "Student Smart Campus AI Database initialized successfully."
            },
            {
                "timestamp": "2026-07-21 10:15:30",
                "user": "admin@campus.edu",
                "action": "Student Added",
                "description": "Added student Aarav Sharma (STU1006) to Computer Science department."
            }
        ]
    }

def init_db():
    """Ensure database directory and JSON files exist with sample data."""
    initial_data = get_initial_data()
    for filename, data in initial_data.items():
        file_path = get_file_path(filename)
        if not os.path.exists(file_path):
            write_json(filename, data)

def read_json(filename: str):
    """Read JSON file data safely."""
    init_db()
    file_path = get_file_path(filename)
    try:
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error reading {filename}: {e}")
        return []

def write_json(filename: str, data):
    """Write data to JSON file safely."""
    file_path = get_file_path(filename)
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error writing {filename}: {e}")
        return False
