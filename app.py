import streamlit as st
import os

# Page Config
st.set_page_config(
    page_title="Student Smart Campus AI System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Import Utilities & Page Handlers from 'modules'
from utils.auth import register_user, authenticate_user
from utils.helpers import log_history
from modules import (
    dashboard,
    add_student,
    update_student,
    students,
    announcements,
    notices,
    history,
    ai_assistant
)

# Initialize Session State
if "user" not in st.session_state:
    st.session_state.user = None

if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"

# Authentication Views (Login / Register)
def show_auth_page():
    st.markdown('<div style="text-align: center; margin-top: 1rem; margin-bottom: 2rem;">', unsafe_allow_html=True)
    st.markdown('<h1 class="gradient-header" style="font-size: 3rem;">🎓 Student Smart Campus AI</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: #9ca3af; font-size: 1.1rem;">Next-Generation Intelligent Academic & Campus Management System</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="glass-container">', unsafe_allow_html=True)
        tab_login, tab_register = st.tabs(["🔒 Account Login", "📝 New Student / Staff Registration"])
        
        # Login Form
        with tab_login:
            st.subheader("Login to Campus Portal")
            
            # Quick 1-Click Demo Login Buttons
            st.markdown("<small style='color:#9ca3af;'>⚡ <b>Instant Demo Access:</b></small>", unsafe_allow_html=True)
            d_col1, d_col2 = st.columns(2)
            if d_col1.button("🔑 Quick Admin Login", key="demo_admin_btn"):
                user_data, msg = authenticate_user("admin@campus.edu", "Admin@123")
                if user_data:
                    st.session_state.user = user_data
                    st.session_state.current_page = "Dashboard"
                    log_history(user_data.get("email"), "User Login", "Admin logged in via quick demo button.")
                    st.rerun()

            if d_col2.button("👨‍🎓 Quick Student Login", key="demo_student_btn"):
                user_data, msg = authenticate_user("alex.morgan@campus.edu", "Student@123")
                if user_data:
                    st.session_state.user = user_data
                    st.session_state.current_page = "Dashboard"
                    log_history(user_data.get("email"), "User Login", "Student logged in via quick demo button.")
                    st.rerun()

            st.markdown("<hr style='border-color:rgba(255,255,255,0.08); margin:1rem 0;'>", unsafe_allow_html=True)

            with st.form("login_form"):
                login_email = st.text_input("Email Address", value="", placeholder="admin@campus.edu")
                login_password = st.text_input("Password", type="password", value="", placeholder="••••••••")
                login_submit = st.form_submit_button("🔑 Login to Portal")
                
                if login_submit:
                    user_data, msg = authenticate_user(login_email.strip(), login_password)
                    if user_data:
                        st.session_state.user = user_data
                        st.session_state.current_page = "Dashboard"
                        log_history(user_data.get("email"), "User Login", f"User {user_data.get('full_name')} logged in successfully.")
                        st.success(f"Welcome back, {user_data.get('full_name')}!")
                        st.rerun()
                    else:
                        st.error(f"⚠️ {msg} (Note: Passwords are case-sensitive. Admin password is 'Admin@123')")

        # Registration Form
        with tab_register:
            st.subheader("Register System Account")
            with st.form("register_form"):
                r_full_name = st.text_input("Full Name*", placeholder="John Doe")
                r_student_id = st.text_input("Student ID*", placeholder="STU2026")
                r_email = st.text_input("Email Address*", placeholder="john.doe@campus.edu")
                r_mobile = st.text_input("Mobile Number*", placeholder="+1-987-654-3210")
                
                c_dept, c_yr = st.columns(2)
                with c_dept:
                    r_dept = st.selectbox("Department*", [
                        "Computer Science",
                        "Data Science",
                        "Electronics",
                        "Mechanical",
                        "Civil Engineering",
                        "Electrical",
                        "Information Technology"
                    ])
                with c_yr:
                    r_year = st.selectbox("Year*", [
                        "1st Year",
                        "2nd Year",
                        "3rd Year",
                        "4th Year",
                        "Faculty / Staff"
                    ])
                    
                r_password = st.text_input("Password*", type="password", placeholder="Min 6 characters")
                r_confirm_password = st.text_input("Confirm Password*", type="password", placeholder="Repeat password")
                
                reg_submit = st.form_submit_button("✨ Register Account")
                
                if reg_submit:
                    success, msg = register_user(
                        r_full_name,
                        r_student_id,
                        r_email,
                        r_mobile,
                        r_dept,
                        r_year,
                        r_password,
                        r_confirm_password
                    )
                    if success:
                        log_history(r_email, "User Registered", f"New user {r_full_name} ({r_student_id}) registered.")
                        st.success(f"🎉 {msg}")
                    else:
                        st.error(f"⚠️ {msg}")
                        
        st.markdown('</div>', unsafe_allow_html=True)

# Main Application Frame (Authenticated)
def show_main_app():
    user = st.session_state.user
    
    # Sidebar Navigation
    with st.sidebar:
        st.markdown('''
            <div style="text-align: center; padding: 1rem 0;">
                <h2 style="margin:0; font-size:1.4rem; background:linear-gradient(135deg, #6366f1, #06b6d4); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">🎓 Smart Campus</h2>
                <small style="color:#9ca3af;">AI Academic Management</small>
            </div>
        ''', unsafe_allow_html=True)
        
        # User Badge
        st.markdown(f'''
            <div style="background: rgba(30, 41, 59, 0.8); padding: 0.75rem; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.1); margin-bottom: 1.5rem;">
                <div style="font-weight: 600; color: #f9fafb;">👤 {user.get('full_name')}</div>
                <div style="font-size: 0.8rem; color: #818cf8;">{user.get('role')} | {user.get('department')}</div>
                <div style="font-size: 0.75rem; color: #9ca3af;">ID: {user.get('student_id')}</div>
            </div>
        ''', unsafe_allow_html=True)
        
        st.markdown("<small style='color:#9ca3af; font-weight:600;'>NAVIGATION MENU</small>", unsafe_allow_html=True)
        
        menu_items = [
            ("📊 Dashboard", "Dashboard"),
            ("➕ Add Student", "Add Student"),
            ("✏️ Update Student", "Update Student"),
            ("👥 View Students", "Students"),
            ("📢 Announcements", "Announcements"),
            ("📋 Notice Board", "Notices"),
            ("📜 Audit History", "History"),
            ("🤖 AI Assistant", "AI Assistant"),
        ]
        
        for label, page_key in menu_items:
            is_active = (st.session_state.current_page == page_key)
            if st.button(label, key=f"btn_{page_key}"):
                st.session_state.current_page = page_key
                st.rerun()

        st.markdown("<br><hr style='border-color:rgba(255,255,255,0.1);'><br>", unsafe_allow_html=True)
        
        # Logout Button
        if st.button("🚪 Logout", key="sidebar_logout_btn"):
            log_history(user.get("email"), "User Logout", f"User {user.get('full_name')} logged out.")
            st.session_state.user = None
            st.session_state.current_page = "Dashboard"
            st.rerun()

    # Dynamic Page Router
    current_page = st.session_state.current_page
    
    if current_page == "Dashboard":
        dashboard.show()
    elif current_page == "Add Student":
        add_student.show()
    elif current_page == "Update Student":
        update_student.show()
    elif current_page == "Students":
        students.show()
    elif current_page == "Announcements":
        announcements.show()
    elif current_page == "Notices":
        notices.show()
    elif current_page == "History":
        history.show()
    elif current_page == "AI Assistant":
        ai_assistant.show()
    else:
        dashboard.show()

# Main Router Execution
if st.session_state.user is None:
    show_auth_page()
else:
    show_main_app()
