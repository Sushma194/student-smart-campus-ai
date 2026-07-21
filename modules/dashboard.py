import streamlit as st
import plotly.express as px
import pandas as pd
from utils.database import read_json
from utils.helpers import get_dashboard_metrics

def show():
    st.markdown('<div class="gradient-header">🎓 Smart Campus Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Real-time overview of student statistics, academic metrics, and active notifications.</div>', unsafe_allow_html=True)
    
    metrics = get_dashboard_metrics()
    
    # Dashboard Cards Row
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-title">Total Students</div>
                <div class="metric-value">{metrics['total_students']}</div>
                <div class="metric-subtitle">Avg CGPA: {metrics['avg_cgpa']}</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with c2:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-title">User Accounts</div>
                <div class="metric-value">{metrics['new_registrations']}</div>
                <div class="metric-subtitle">Registered System Users</div>
            </div>
        ''', unsafe_allow_html=True)
        
    with c3:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-title">Announcements</div>
                <div class="metric-value">{metrics['announcements_count']}</div>
                <div class="metric-subtitle">Active Campus Events</div>
            </div>
        ''', unsafe_allow_html=True)
        
    with c4:
        st.markdown(f'''
            <div class="metric-card">
                <div class="metric-title">Notice Board</div>
                <div class="metric-value">{metrics['notices_count']}</div>
                <div class="metric-subtitle">Circulars & Bulletins</div>
            </div>
        ''', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Load Students for Charts
    students = read_json("students.json")
    df = pd.DataFrame(students)
    
    if not df.empty:
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.markdown('<div class="glass-container">', unsafe_allow_html=True)
            st.subheader("📊 Students by Department")
            dept_counts = df['department'].value_counts().reset_index()
            dept_counts.columns = ['Department', 'Count']
            
            fig_dept = px.pie(
                dept_counts, 
                values='Count', 
                names='Department', 
                hole=0.45,
                color_discrete_sequence=px.colors.sequential.Darkmint
            )
            fig_dept.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#f9fafb', family='Inter'),
                margin=dict(t=20, b=20, l=10, r=10),
                legend=dict(orientation="h", yanchor="bottom", y=-0.2)
            )
            st.plotly_chart(fig_dept)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col_right:
            st.markdown('<div class="glass-container">', unsafe_allow_html=True)
            st.subheader("📈 Students by Academic Year")
            year_counts = df['year'].value_counts().reset_index()
            year_counts.columns = ['Year', 'Count']
            
            fig_year = px.bar(
                year_counts, 
                x='Year', 
                y='Count',
                color='Year',
                color_discrete_sequence=px.colors.sequential.Electric
            )
            fig_year.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#f9fafb', family='Inter'),
                xaxis=dict(showgrid=False),
                yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
                margin=dict(t=20, b=20, l=10, r=10),
                showlegend=False
            )
            st.plotly_chart(fig_year)
            st.markdown('</div>', unsafe_allow_html=True)

        # CGPA vs Attendance Correlation Chart
        st.markdown('<div class="glass-container">', unsafe_allow_html=True)
        st.subheader("🎯 CGPA vs. Attendance Percentage Analysis")
        fig_scatter = px.scatter(
            df,
            x='attendance',
            y='cgpa',
            color='department',
            size='cgpa',
            hover_data=['name', 'student_id', 'year'],
            labels={'attendance': 'Attendance (%)', 'cgpa': 'CGPA (0 - 4.0)'},
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig_scatter.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#f9fafb', family='Inter'),
            xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            margin=dict(t=20, b=20, l=10, r=10)
        )
        st.plotly_chart(fig_scatter)
        st.markdown('</div>', unsafe_allow_html=True)
        
    else:
        st.info("No student records available yet. Add new students to render analytics charts.")

    # Recent Activity & Quick Actions Section
    q_col, act_col = st.columns([1, 2])
    
    with q_col:
        st.markdown('<div class="glass-container">', unsafe_allow_html=True)
        st.subheader("⚡ Quick Actions")
        if st.button("➕ Add New Student", key="qa_add_btn"):
            st.session_state.current_page = "Add Student"
            st.rerun()
        if st.button("📢 Add Announcement", key="qa_ann_btn"):
            st.session_state.current_page = "Announcements"
            st.rerun()
        if st.button("📋 Post New Notice", key="qa_not_btn"):
            st.session_state.current_page = "Notices"
            st.rerun()
        if st.button("🤖 Open AI Assistant", key="qa_ai_btn"):
            st.session_state.current_page = "AI Assistant"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with act_col:
        st.markdown('<div class="glass-container">', unsafe_allow_html=True)
        st.subheader("🕒 Recent Activity History")
        history = read_json("history.json")
        if history:
            for item in history[:5]:
                st.markdown(f"• **{item.get('timestamp')}** - `{item.get('user')}`: **{item.get('action')}** ({item.get('description')})")
        else:
            st.write("No recent history recorded.")
        st.markdown('</div>', unsafe_allow_html=True)
