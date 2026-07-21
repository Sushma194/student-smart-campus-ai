import streamlit as st
from utils.database import read_json, write_json
from utils.helpers import log_history
from datetime import date, datetime

def show():
    st.markdown('<div class="gradient-header">📢 Campus Announcements</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Manage and view official university events, hackathons, and news.</div>', unsafe_allow_html=True)
    
    announcements = read_json("announcements.json")
    
    t1, t2, t3 = st.tabs(["📋 View Announcements", "➕ Add Announcement", "✏️ Edit / Delete"])
    
    with t1:
        if not announcements:
            st.info("No active announcements at the moment.")
        else:
            for item in announcements:
                st.markdown(f'''
                    <div class="announcement-card">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <h3 style="margin:0; color:#f9fafb;">{item.get('title')}</h3>
                            <span style="color:#9ca3af; font-size:0.85rem;">📅 {item.get('date')}</span>
                        </div>
                        <p style="color:#cbd5e1; margin-top:0.75rem;">{item.get('description')}</p>
                        <div style="color:#818cf8; font-size:0.85rem; font-weight:500;">Posted by: {item.get('posted_by')}</div>
                    </div>
                ''', unsafe_allow_html=True)
                
    with t2:
        st.markdown('<div class="glass-container">', unsafe_allow_html=True)
        st.subheader("Create New Announcement")
        
        with st.form("add_announcement_form", clear_on_submit=True):
            title = st.text_input("Announcement Title*", placeholder="e.g., Annual Tech Symposium 2026")
            description = st.text_area("Description*", placeholder="Provide comprehensive details about the announcement...")
            ann_date = st.date_input("Event / Announcement Date*", value=date.today())
            current_user_name = st.session_state.get("user", {}).get("full_name", "Campus Admin")
            posted_by = st.text_input("Posted By*", value=current_user_name)
            
            submitted = st.form_submit_button("📢 Publish Announcement")
            if submitted:
                if not title.strip() or not description.strip() or not posted_by.strip():
                    st.error("⚠️ All fields are required.")
                else:
                    new_id = max([a.get("id", 0) for a in announcements], default=0) + 1
                    new_item = {
                        "id": new_id,
                        "title": title.strip(),
                        "description": description.strip(),
                        "date": str(ann_date),
                        "posted_by": posted_by.strip()
                    }
                    announcements.insert(0, new_item)
                    if write_json("announcements.json", announcements):
                        current_user = st.session_state.get("user", {}).get("email", "Admin")
                        log_history(current_user, "Announcement Added", f"Published announcement: {title}")
                        st.success("🎉 Announcement published successfully!")
                        st.rerun()
                    else:
                        st.error("❌ Failed to save announcement.")
        st.markdown('</div>', unsafe_allow_html=True)

    with t3:
        if not announcements:
            st.info("No announcements available to edit.")
        else:
            st.markdown('<div class="glass-container">', unsafe_allow_html=True)
            ann_options = {f"#{a.get('id')} - {a.get('title')}": a for a in announcements}
            selected_label = st.selectbox("Select Announcement to Edit/Delete:", list(ann_options.keys()))
            selected_ann = ann_options[selected_label]
            
            with st.form("edit_announcement_form"):
                e_title = st.text_input("Title", value=selected_ann.get("title"))
                e_desc = st.text_area("Description", value=selected_ann.get("description"))
                try:
                    default_date = datetime.strptime(selected_ann.get("date"), "%Y-%m-%d").date()
                except Exception:
                    default_date = date.today()
                e_date = st.date_input("Date", value=default_date)
                e_posted = st.text_input("Posted By", value=selected_ann.get("posted_by"))
                
                b1, b2 = st.columns(2)
                save_edit = b1.form_submit_button("💾 Save Changes")
                delete_btn = b2.form_submit_button("🗑️ Delete Announcement")
                
                if save_edit:
                    for a in announcements:
                        if a.get("id") == selected_ann.get("id"):
                            a["title"] = e_title.strip()
                            a["description"] = e_desc.strip()
                            a["date"] = str(e_date)
                            a["posted_by"] = e_posted.strip()
                            break
                    if write_json("announcements.json", announcements):
                        current_user = st.session_state.get("user", {}).get("email", "Admin")
                        log_history(current_user, "Announcement Updated", f"Updated announcement: {e_title}")
                        st.success("✅ Announcement updated!")
                        st.rerun()

                if delete_btn:
                    updated_anns = [a for a in announcements if a.get("id") != selected_ann.get("id")]
                    if write_json("announcements.json", updated_anns):
                        current_user = st.session_state.get("user", {}).get("email", "Admin")
                        log_history(current_user, "Announcement Deleted", f"Deleted announcement: {selected_ann.get('title')}")
                        st.success("🗑️ Announcement deleted!")
                        st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
