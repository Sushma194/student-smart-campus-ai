import streamlit as st
from utils.database import read_json, write_json
from utils.auth import validate_email
from utils.helpers import log_history

def show():
    st.markdown('<div class="gradient-header">✏️ Update / Delete Student</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Search, modify, or remove existing student profiles.</div>', unsafe_allow_html=True)
    
    students = read_json("students.json")
    if not students:
        st.info("No student records available to modify.")
        return

    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    
    student_options = {f"{s.get('student_id')} - {s.get('name')} ({s.get('department')})": s for s in students}
    selected_label = st.selectbox("Select Student to Edit / Delete:", list(student_options.keys()))
    
    selected_student = student_options[selected_label]
    target_id = selected_student.get("student_id")
    
    st.markdown("---")
    
    with st.form("update_student_form"):
        st.subheader(f"Editing Details for: {selected_student.get('name')} ({target_id})")
        col1, col2 = st.columns(2)
        
        dept_list = ["Computer Science", "Data Science", "Electronics", "Mechanical", "Civil Engineering", "Electrical", "Information Technology"]
        year_list = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
        
        dept_idx = dept_list.index(selected_student.get("department")) if selected_student.get("department") in dept_list else 0
        year_idx = year_list.index(selected_student.get("year")) if selected_student.get("year") in year_list else 0

        with col1:
            name = st.text_input("Full Name*", value=selected_student.get("name", ""))
            email = st.text_input("Email Address*", value=selected_student.get("email", ""))
            phone = st.text_input("Phone Number*", value=selected_student.get("phone", ""))
            department = st.selectbox("Department*", dept_list, index=dept_idx)
            
        with col2:
            year = st.selectbox("Academic Year*", year_list, index=year_idx)
            attendance = st.number_input("Attendance Percentage (%)*", min_value=0.0, max_value=100.0, value=float(selected_student.get("attendance", 80.0)), step=0.5)
            cgpa = st.number_input("CGPA (Scale 0.0 - 4.0)*", min_value=0.0, max_value=4.0, value=float(selected_student.get("cgpa", 3.0)), step=0.01)

        b1, b2 = st.columns(2)
        with b1:
            save_submitted = st.form_submit_button("💾 Save Changes")
            
        if save_submitted:
            if not name.strip() or not email.strip() or not phone.strip():
                st.error("⚠️ Fields cannot be empty.")
                return
            if not validate_email(email.strip()):
                st.error("⚠️ Invalid email format.")
                return

            for s in students:
                if s.get("student_id") == target_id:
                    s["name"] = name.strip()
                    s["email"] = email.strip().lower()
                    s["phone"] = phone.strip()
                    s["department"] = department
                    s["year"] = year
                    s["attendance"] = float(attendance)
                    s["cgpa"] = float(cgpa)
                    break
                    
            if write_json("students.json", students):
                current_user = st.session_state.get("user", {}).get("email", "Admin")
                log_history(current_user, "Student Updated", f"Updated student profile for {name} ({target_id}).")
                st.success("✅ Student details updated successfully!")
                st.rerun()
            else:
                st.error("❌ Failed to update record in database.")

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-container" style="border-color: rgba(239, 68, 68, 0.4);">', unsafe_allow_html=True)
    st.subheader("⚠️ Delete Student Record")
    st.write(f"Warning: Deleting **{selected_student.get('name')} ({target_id})** cannot be undone.")
    
    confirm_delete = st.checkbox(f"I confirm I want to permanently delete {selected_student.get('name')}")
    if st.button("🗑️ Delete Student", disabled=not confirm_delete):
        new_students = [s for s in students if s.get("student_id") != target_id]
        if write_json("students.json", new_students):
            current_user = st.session_state.get("user", {}).get("email", "Admin")
            log_history(current_user, "Student Deleted", f"Deleted student {selected_student.get('name')} ({target_id}).")
            st.success(f"🗑️ Student {selected_student.get('name')} deleted successfully!")
            st.rerun()
        else:
            st.error("❌ Failed to delete student from database.")
            
    st.markdown('</div>', unsafe_allow_html=True)
