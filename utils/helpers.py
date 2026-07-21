from datetime import datetime
from utils.database import read_json, write_json
import pandas as pd

def log_history(user_email_or_name: str, action: str, description: str):
    """Log user action to history.json."""
    history = read_json("history.json")
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user": user_email_or_name,
        "action": action,
        "description": description
    }
    history.insert(0, log_entry)  # Store newest first
    write_json("history.json", history)

def get_dashboard_metrics():
    """Retrieve summary metrics for the dashboard."""
    students = read_json("students.json")
    users = read_json("users.json")
    announcements = read_json("announcements.json")
    notices = read_json("notices.json")
    
    total_students = len(students)
    total_users = len(users)
    total_announcements = len(announcements)
    total_notices = len(notices)
    
    # Calculate average CGPA and attendance
    avg_cgpa = round(sum(s.get("cgpa", 0) for s in students) / total_students, 2) if total_students > 0 else 0
    avg_attendance = round(sum(s.get("attendance", 0) for s in students) / total_students, 1) if total_students > 0 else 0
    
    return {
        "total_students": total_students,
        "new_registrations": total_users,
        "announcements_count": total_announcements,
        "notices_count": total_notices,
        "avg_cgpa": avg_cgpa,
        "avg_attendance": avg_attendance
    }

def generate_ai_response(prompt: str, current_user_name: str = "Student") -> str:
    """Smart Campus AI engine: parses student queries and generates intelligent responses."""
    query = prompt.lower().strip()
    
    students = read_json("students.json")
    notices = read_json("notices.json")
    announcements = read_json("announcements.json")
    
    # 1. Summaries of Notices & Announcements
    if "notice" in query or "exam" in query or "schedule" in query:
        if not notices:
            return "📢 Currently, there are no notices posted on the Notice Board."
        res = "📋 **Latest Campus Notices:**\n\n"
        for n in notices[:3]:
            res += f"- **[{n.get('priority', 'Normal')}] {n.get('title')}** ({n.get('date')}): {n.get('content')}\n"
        return res

    if "announcement" in query or "event" in query or "hackathon" in query or "sports" in query:
        if not announcements:
            return "📢 No active campus announcements at the moment."
        res = "🎉 **Upcoming Campus Announcements & Events:**\n\n"
        for a in announcements[:3]:
            res += f"- **{a.get('title')}** ({a.get('date')}) by *{a.get('posted_by')}*:\n  {a.get('description')}\n\n"
        return res

    # 2. Student performance and department statistics queries
    if "student" in query or "count" in query or "total" in query or "stat" in query or "cgpa" in query or "department" in query:
        df = pd.DataFrame(students)
        if df.empty:
            return "📊 No student records found in the system database."
        
        total = len(df)
        top_student = df.loc[df['cgpa'].idxmax()] if 'cgpa' in df and not df.empty else None
        dept_counts = df['department'].value_counts().to_dict() if 'department' in df else {}
        avg_cgpa = round(df['cgpa'].mean(), 2) if 'cgpa' in df else 0
        avg_att = round(df['attendance'].mean(), 1) if 'attendance' in df else 0

        res = f"🤖 **Smart Campus Insights for {current_user_name}:**\n\n"
        res += f"• **Total Enrolled Students:** {total}\n"
        res += f"• **Average Campus CGPA:** {avg_cgpa}\n"
        res += f"• **Average Attendance:** {avg_att}%\n\n"
        if top_student is not None:
            res += f"🌟 **Top Academic Performer:** {top_student.get('name')} ({top_student.get('department')}) with CGPA **{top_student.get('cgpa')}**!\n\n"
        res += "**Department Breakdown:**\n"
        for dept, cnt in dept_counts.items():
            res += f"- {dept}: {cnt} student(s)\n"
        return res

    # 3. Specific student search by name or ID
    for s in students:
        if s.get("student_id", "").lower() in query or s.get("name", "").lower() in query:
            return (f"🔎 **Student Profile Found:**\n\n"
                    f"• **Name:** {s.get('name')}\n"
                    f"• **ID:** {s.get('student_id')}\n"
                    f"• **Department:** {s.get('department')}\n"
                    f"• **Year:** {s.get('year')}\n"
                    f"• **CGPA:** {s.get('cgpa')}\n"
                    f"• **Attendance:** {s.get('attendance')}%\n"
                    f"• **Contact Email:** {s.get('email')}")

    # 4. General Campus FAQ
    if "library" in query or "hours" in query:
        return "📚 **Library Information:** Central Campus Library is open Mon-Sat from 8:00 AM to 10:00 PM. During exam weeks, 24/7 access is available!"
    
    if "contact" in query or "help" in query or "admin" in query:
        return "📞 **Campus Administration Contact:**\n- Office: Administration Building, Room 204\n- Email: admin@campus.edu\n- Phone: +1-987-654-3210"
    
    if "hi" in query or "hello" in query or "hey" in query:
        return f"👋 Hello {current_user_name}! I am your **Smart Campus AI Assistant**. You can ask me about students, announcements, notices, exams, or department analytics!"

    # Default fallback answer with suggestions
    return (f"🤖 Hello {current_user_name}! I am your Smart Campus AI Assistant. Here is what I can help you with:\n\n"
            f"1. Ask **'Show exam notices'** or **'Latest announcements'**\n"
            f"2. Ask **'Student statistics'** or **'Department breakdown'**\n"
            f"3. Search a student by typing their name or ID (e.g. **'STU1001'** or **'Alex'**)\n"
            f"4. Ask **'Library hours'** or **'Admin contact'**")
