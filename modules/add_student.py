import streamlit as st
from utils.database import read_json, write_json
from utils.auth import validate_email
from utils.helpers import log_history
from datetime import datetime

def show():
    st.markdown('<div class="gradient-header">➕ Add New Student</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Register a new student record into the Smart Campus database.</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    
    with st.form("add_student_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            student_id = st.text_input("Student ID*", placeholder="e.g., STU1009")
            name = st.text_input("Full Name*", placeholder="e.g., Jane Doe")
            email = st.text_input("Email Address*", placeholder="jane.doe@campus.edu")
            phone = st.text_input("Phone Number*", placeholder="+1-987-654-3219")
            
        with col2:
            department = st.selectbox("Department*", [
                "Computer Science",
                "Data Science",
                "Electronics",
                "Mechanical",
                "Civil Engineering",
                "Electrical",
                "Information Technology"
            ])
            year = st.selectbox("Academic Year*", [
                "1st Year",
                "2nd Year",
                "3rd Year",
                "4th Year"
            ])
            attendance = st.number_input("Attendance Percentage (%)*", min_value=0.0, max_value=100.0, value=85.0, step=0.5)
            cgpa = st.number_input("CGPA (Scale 0.0 - 4.0)*", min_value=0.0, max_value=4.0, value=3.5, step=0.01)
            
        submitted = st.form_submit_button("Save Student Record")
        
        if submitted:
            if not student_id.strip() or not name.strip() or not email.strip() or not phone.strip():
                st.error("⚠️ Please fill in all required fields marked with *.")
                return
                
            if not validate_email(email.strip()):
                st.error("⚠️ Please enter a valid email address.")
                return
                
            students = read_json("students.json")
            
            for s in students:
                if s.get("student_id", "").upper() == student_id.strip().upper():
                    st.error(f"⚠️ Student with ID '{student_id.strip().upper()}' already exists.")
                    return
                if s.get("email", "").lower() == email.strip().lower():
                    st.error(f"⚠️ Student with Email '{email.strip().lower()}' already exists.")
                    return
                    
            new_student = {
                "student_id": student_id.strip().upper(),
                "name": name.strip(),
                "email": email.strip().lower(),
                "phone": phone.strip(),
                "department": department,
                "year": year,
                "attendance": float(attendance),
                "cgpa": float(cgpa),
                "registered_date": datetime.now().strftime("%Y-%m-%d")
            }
            
            students.append(new_student)
            if write_json("students.json", students):
                current_user = st.session_state.get("user", {}).get("email", "Admin")
                log_history(current_user, "Student Added", f"Added student {name} ({student_id.upper()}) to {department}.")
                st.success(f"🎉 Student {name} ({student_id.upper()}) registered successfully!")
            else:
                st.error("❌ Database write failed. Please try again.")

    st.markdown('</div>', unsafe_allow_html=True)
