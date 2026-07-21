import streamlit as st
import pandas as pd
from utils.database import read_json

def show():
    st.markdown('<div class="gradient-header">👥 Student Directory</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Browse, search, filter, and export all registered students.</div>', unsafe_allow_html=True)
    
    students = read_json("students.json")
    if not students:
        st.info("No student records available.")
        return
        
    df = pd.DataFrame(students)
    
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        search_query = st.text_input("🔍 Search Students", placeholder="Search by name, ID, email...")
        
    with col2:
        departments = ["All"] + list(df['department'].unique()) if 'department' in df else ["All"]
        selected_dept = st.selectbox("Filter by Department", departments)
        
    with col3:
        years = ["All"] + list(df['year'].unique()) if 'year' in df else ["All"]
        selected_year = st.selectbox("Filter by Year", years)
        
    with col4:
        sort_by = st.selectbox("Sort By", ["Student ID", "Name", "CGPA (High to Low)", "Attendance (High to Low)"])

    st.markdown('</div>', unsafe_allow_html=True)

    filtered_df = df.copy()
    
    if search_query.strip():
        sq = search_query.strip().lower()
        filtered_df = filtered_df[
            filtered_df['name'].str.lower().str.contains(sq, na=False) |
            filtered_df['student_id'].str.lower().str.contains(sq, na=False) |
            filtered_df['email'].str.lower().str.contains(sq, na=False) |
            filtered_df['department'].str.lower().str.contains(sq, na=False)
        ]
        
    if selected_dept != "All":
        filtered_df = filtered_df[filtered_df['department'] == selected_dept]
        
    if selected_year != "All":
        filtered_df = filtered_df[filtered_df['year'] == selected_year]
        
    if sort_by == "Name":
        filtered_df = filtered_df.sort_values(by="name")
    elif sort_by == "CGPA (High to Low)":
        filtered_df = filtered_df.sort_values(by="cgpa", ascending=False)
    elif sort_by == "Attendance (High to Low)":
        filtered_df = filtered_df.sort_values(by="attendance", ascending=False)
    else:
        filtered_df = filtered_df.sort_values(by="student_id")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Matching Records", len(filtered_df))
    if not filtered_df.empty:
        m2.metric("Avg CGPA", round(filtered_df['cgpa'].mean(), 2))
        m3.metric("Avg Attendance", f"{round(filtered_df['attendance'].mean(), 1)}%")
        top_perf = filtered_df.loc[filtered_df['cgpa'].idxmax()]['name']
        m4.metric("Top Performer", top_perf)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    if not filtered_df.empty:
        display_df = filtered_df.rename(columns={
            "student_id": "Student ID",
            "name": "Full Name",
            "email": "Email",
            "phone": "Phone",
            "department": "Department",
            "year": "Year",
            "attendance": "Attendance (%)",
            "cgpa": "CGPA",
            "registered_date": "Registered On"
        })
        
        st.dataframe(
            display_df,
            hide_index=True
        )
        
        csv_data = display_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Student Data (CSV)",
            data=csv_data,
            file_name="smart_campus_students.csv",
            mime="text/csv"
        )
    else:
        st.warning("No student records match your search criteria.")
        
    st.markdown('</div>', unsafe_allow_html=True)
