import streamlit as st
from utils.helpers import generate_ai_response

def show():
    st.markdown('<div class="gradient-header">🤖 Smart Campus AI Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Ask questions about student records, notices, announcements, or general campus information.</div>', unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        user_name = st.session_state.get("user", {}).get("full_name", "Student")
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": f"👋 Hello {user_name}! I am your **Smart Campus AI Assistant**. How can I assist you today?"
            }
        ]

    st.markdown('<div class="glass-container" style="padding:1rem;">', unsafe_allow_html=True)
    st.markdown("<small style='color:#9ca3af;'>💡 <b>Quick Suggested Queries:</b></small>", unsafe_allow_html=True)
    q1, q2, q3, q4 = st.columns(4)
    
    selected_suggestion = None
    if q1.button("📋 Latest Exam Notices"):
        selected_suggestion = "Show latest exam notices"
    if q2.button("📊 Department Stats"):
        selected_suggestion = "Show department statistics"
    if q3.button("🎉 Upcoming Events"):
        selected_suggestion = "Show upcoming announcements and events"
    if q4.button("📚 Library Hours"):
        selected_suggestion = "What are the library hours?"
        
    st.markdown('</div>', unsafe_allow_html=True)

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_prompt = st.chat_input("Ask any campus question or student query...")
    
    if selected_suggestion:
        user_prompt = selected_suggestion

    if user_prompt:
        st.session_state.chat_history.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        current_user_name = st.session_state.get("user", {}).get("full_name", "Student")
        response_text = generate_ai_response(user_prompt, current_user_name)
        
        st.session_state.chat_history.append({"role": "assistant", "content": response_text})
        with st.chat_message("assistant"):
            st.markdown(response_text)
            
        if selected_suggestion:
            st.rerun()
