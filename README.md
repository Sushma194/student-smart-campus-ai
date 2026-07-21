#Live Demo  : https://student-smart-campus-ai-bbz5.onrender.com/


#🎓 Student Smart Campus AI System

A complete, production-ready, dark-themed **Student Smart Campus AI System** built using **Python, Streamlit, Plotly, and JSON Flat-File Database**.

---

## ✨ System Features

1. **🔐 Authentication & Security Module**
   - User registration with validation (Email, Password strength, duplicate detection).
   - Password hashing (SHA-256 with custom salt).
   - Session-based login/logout and user role tracking (`users.json`).
   - Demo Admin (`admin@campus.edu`) & Student (`alex.morgan@campus.edu`) accounts provided out-of-the-box.

2. **📊 Dynamic Smart Dashboard**
   - Glassmorphic summary metric cards (Total Students, User Registrations, Active Announcements, Notices).
   - Interactive Plotly Charts:
     - Donut Chart: Students by Department
     - Bar Chart: Students by Academic Year
     - Scatter Plot: CGPA vs. Attendance Correlation
   - Quick action shortcuts and recent activity feed.

3. **👥 Comprehensive Student Management**
   - **Add Student**: Form validation, uniqueness check for Student ID/Email, auto-calculates registered date.
   - **Update / Delete Student**: Search & select student, live field editing, deletion modal with confirmation.
   - **View Directory**: Search by name/ID/email, multi-column filters (Department, Year), sorting (CGPA, Attendance, Name), and **CSV Export**.

4. **📢 Campus Announcements**
   - Publish campus events, hackathons, and news with title, description, event date, and publisher metadata.
   - Full CRUD operations stored in `announcements.json`.

5. **📋 Priority Notice Board**
   - Official university bulletins categorized by priority levels (**High**, **Medium**, **Low**).
   - Priority filter & color-coded badge tags.
   - Stored in `notices.json`.

6. **📜 Action Audit History Log**
   - Tracks all system operations (Login, Logout, Student Added/Updated/Deleted, Notice Added, Announcement Added).
   - Timestamps, user email, action type, and detailed description.
   - Filter by user or action type + **CSV Download**.

7. **🤖 Smart Campus AI Assistant**
   - Real-time conversational AI bot with `st.chat_message` interface and session history.
   - Capable of answering queries regarding notices, announcements, student statistics, department breakdowns, top performers, library hours, and administration contact details.
   - Includes quick suggested query buttons.

8. **🎨 Modern UI/UX**
   - Custom Glassmorphism dark-theme CSS (`assets/style.css`).
   - Animated gradients, responsive layout, intuitive sidebar menu.

---

## 📁 Project Structure

```text
student-smart-campus/
├── app.py                      # Main Application Router & Auth Handler
├── pages/
│   ├── dashboard.py            # Analytics Dashboard & Plotly Charts
│   ├── add_student.py          # Student Registration Form
│   ├── update_student.py       # Edit / Delete Student Records
│   ├── students.py             # Student Directory, Search, Filter & CSV Export
│   ├── announcements.py       # Announcement CRUD Page
│   ├── notices.py              # Priority Notice Board Management
│   ├── history.py              # Audit History & Logs Export
│   └── ai_assistant.py         # Smart Campus AI Assistant Chatbot
├── database/
│   ├── users.json              # System User Accounts
│   ├── students.json           # Student Database Records
│   ├── announcements.json      # Announcements Data
│   ├── notices.json            # Notice Bulletins
│   └── history.json            # System Audit Trail
├── utils/
│   ├── auth.py                 # Security, Hashing & Validation Logic
│   ├── database.py             # JSON I/O & Auto-Initialization Engine
│   └── helpers.py              # History Logger, Metrics & AI Knowledge Engine
├── assets/
│   └── style.css               # Modern Dark-Theme Glassmorphism Stylesheet
├── requirements.txt            # Dependencies List
├── render.yaml                 # Deployment Blueprint for Render
└── README.md                   # Complete Documentation
```

---

## 🔑 Default Credentials

The system auto-initializes initial sample datasets on first startup:

- **Admin Account:**
  - **Email:** `admin@campus.edu`
  - **Password:** `Admin@123`

- **Student Account:**
  - **Email:** `alex.morgan@campus.edu`
  - **Password:** `Student@123`

*(You can also register a new account on the registration tab.)*

---

## 🚀 Local Setup & Installation

1. **Clone or Navigate to the Workspace Directory:**
   ```bash
   cd "student smart campous ai"
   ```

2. **Install Required Python Packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit Application:**
   ```bash
   streamlit run app.py
   ```

4. Open your browser at `http://localhost:8501`.

---

## ☁️ Deployment on Render

This project is configured for automated deployment on **Render**:

1. Push this project to your GitHub repository.
2. Sign in to [Render](https://render.com).
3. Click **New +** -> **Blueprint**.
4. Connect your repository containing `render.yaml`.
5. Render will automatically detect `render.yaml` and configure the Streamlit Web Service!

Manual Render Web Service Configuration:
- **Environment:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`

---

## 🛡️ Error Handling & Reliability

- **Auto-Initialization:** Automatically creates the `database/` directory and pre-populates all `.json` files if missing.
- **Input Sanitization:** Validates emails, passwords, student ID formatting, and number bounds.
- **Audit Tracking:** Logs every modification continuously to `history.json`.



