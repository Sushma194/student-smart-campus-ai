import streamlit as st
from utils.database import read_json, write_json
from utils.helpers import log_history
from datetime import date, datetime

def show():
    st.markdown('<div class="gradient-header">📋 Notice Board</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Official university notices, exam alerts, and priority directives.</div>', unsafe_allow_html=True)
    
    notices = read_json("notices.json")
    
    t1, t2, t3 = st.tabs(["📌 Active Notices", "➕ Post New Notice", "✏️ Edit / Delete Notices"])
    
    with t1:
        if not notices:
            st.info("No active notices posted.")
        else:
            col_filter, _ = st.columns([1, 2])
            with col_filter:
                p_filter = st.selectbox("Filter by Priority:", ["All Priorities", "High", "Medium", "Low"])
                
            filtered_notices = notices
            if p_filter != "All Priorities":
                filtered_notices = [n for n in notices if n.get("priority", "Low") == p_filter]
                
            for n in filtered_notices:
                priority = n.get("priority", "Low")
                badge_class = "badge-high" if priority == "High" else ("badge-medium" if priority == "Medium" else "badge-low")
                
                st.markdown(f'''
                    <div class="glass-container">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <h3 style="margin:0; color:#f9fafb;">{n.get('title')}</h3>
                            <div>
                                <span class="badge {badge_class}">{priority} Priority</span>
                                <span style="color:#9ca3af; font-size:0.85rem; margin-left:10px;">📅 {n.get('date')}</span>
                            </div>
                        </div>
                        <p style="color:#cbd5e1; margin-top:1rem; font-size:0.95rem; line-height:1.6;">{n.get('content')}</p>
                    </div>
                ''', unsafe_allow_html=True)

    with t2:
        st.markdown('<div class="glass-container">', unsafe_allow_html=True)
        st.subheader("Post New Official Notice")
        with st.form("add_notice_form", clear_on_submit=True):
            title = st.text_input("Notice Title*", placeholder="e.g., Final Exam Schedule Release")
            content = st.text_area("Notice Content*", placeholder="Detailed information regarding the notice...")
            notice_date = st.date_input("Date*", value=date.today())
            priority = st.selectbox("Priority Level*", ["High", "Medium", "Low"], index=1)
            
            submitted = st.form_submit_button("📋 Post Notice", use_container_width=True)
            if submitted:
                if not title.strip() or not content.strip():
                    st.error("⚠️ Title and Content fields are required.")
                else:
                    new_id = max([n.get("id", 0) for n in notices], default=0) + 1
                    new_item = {
                        "id": new_id,
                        "title": title.strip(),
                        "content": content.strip(),
                        "date": str(notice_date),
                        "priority": priority
                    }
                    notices.insert(0, new_item)
                    if write_json("notices.json", notices):
                        current_user = st.session_state.get("user", {}).get("email", "Admin")
                        log_history(current_user, "Notice Added", f"Posted [{priority}] notice: {title}")
                        st.success("✅ Notice posted successfully!")
                        st.rerun()
                    else:
                        st.error("❌ Failed to save notice.")
        st.markdown('</div>', unsafe_allow_html=True)

    with t3:
        if not notices:
            st.info("No notices available to edit.")
        else:
            st.markdown('<div class="glass-container">', unsafe_allow_html=True)
            notice_opts = {f"[{n.get('priority')}] #{n.get('id')} - {n.get('title')}": n for n in notices}
            selected_label = st.selectbox("Select Notice to Edit/Delete:", list(notice_opts.keys()))
            selected_n = notice_opts[selected_label]
            
            with st.form("edit_notice_form"):
                e_title = st.text_input("Notice Title", value=selected_n.get("title"))
                e_content = st.text_area("Content", value=selected_n.get("content"))
                try:
                    default_date = datetime.strptime(selected_n.get("date"), "%Y-%m-%d").date()
                except Exception:
                    default_date = date.today()
                e_date = st.date_input("Date", value=default_date)
                p_opts = ["High", "Medium", "Low"]
                p_idx = p_opts.index(selected_n.get("priority")) if selected_n.get("priority") in p_opts else 1
                e_priority = st.selectbox("Priority Level", p_opts, index=p_idx)
                
                b1, b2 = st.columns(2)
                save_edit = b1.form_submit_button("💾 Save Changes", use_container_width=True)
                delete_btn = b2.form_submit_button("🗑️ Delete Notice", use_container_width=True)
                
                if save_edit:
                    for n in notices:
                        if n.get("id") == selected_n.get("id"):
                            n["title"] = e_title.strip()
                            n["content"] = e_content.strip()
                            n["date"] = str(e_date)
                            n["priority"] = e_priority
                            break
                    if write_json("notices.json", notices):
                        current_user = st.session_state.get("user", {}).get("email", "Admin")
                        log_history(current_user, "Notice Updated", f"Updated notice: {e_title}")
                        st.success("✅ Notice updated successfully!")
                        st.rerun()

                if delete_btn:
                    updated_notices = [n for n in notices if n.get("id") != selected_n.get("id")]
                    if write_json("notices.json", updated_notices):
                        current_user = st.session_state.get("user", {}).get("email", "Admin")
                        log_history(current_user, "Notice Deleted", f"Deleted notice: {selected_n.get('title')}")
                        st.success("🗑️ Notice deleted successfully!")
                        st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
