import streamlit as st
import pandas as pd
from utils.database import read_json

def show():
    st.markdown('<div class="gradient-header">📜 Audit History Log</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Complete security log of all user activities, database updates, and system events.</div>', unsafe_allow_html=True)
    
    history = read_json("history.json")
    if not history:
        st.info("No activity history logged yet.")
        return
        
    df = pd.DataFrame(history)
    
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        search_q = st.text_input("🔍 Search History", placeholder="Search description, user, action...")
        
    with col2:
        actions = ["All Actions"] + list(df['action'].unique()) if 'action' in df else ["All Actions"]
        selected_action = st.selectbox("Filter by Action", actions)
        
    with col3:
        users = ["All Users"] + list(df['user'].unique()) if 'user' in df else ["All Users"]
        selected_user = st.selectbox("Filter by User", users)
        
    st.markdown('</div>', unsafe_allow_html=True)

    filtered_df = df.copy()
    
    if search_q.strip():
        sq = search_q.strip().lower()
        filtered_df = filtered_df[
            filtered_df['description'].str.lower().str.contains(sq, na=False) |
            filtered_df['user'].str.lower().str.contains(sq, na=False) |
            filtered_df['action'].str.lower().str.contains(sq, na=False) |
            filtered_df['timestamp'].str.lower().str.contains(sq, na=False)
        ]
        
    if selected_action != "All Actions":
        filtered_df = filtered_df[filtered_df['action'] == selected_action]
        
    if selected_user != "All Users":
        filtered_df = filtered_df[filtered_df['user'] == selected_user]

    st.markdown(f"**Total Records Found:** `{len(filtered_df)}` log entries.")
    
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    if not filtered_df.empty:
        display_df = filtered_df.rename(columns={
            "timestamp": "Timestamp",
            "user": "User",
            "action": "Action Type",
            "description": "Details & Description"
        })
        
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )
        
        csv_data = display_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download History CSV",
            data=csv_data,
            file_name="campus_audit_history.csv",
            mime="text/csv"
        )
    else:
        st.warning("No log entries match your filter criteria.")
    st.markdown('</div>', unsafe_allow_html=True)
