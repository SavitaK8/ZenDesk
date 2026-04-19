import streamlit as st
import os
import time
from focus_manager import FocusManager
from file_organizer import organize_folder

# Initialize Session State Variables
if 'focus_manager' not in st.session_state:
    st.session_state.focus_manager = FocusManager()
    
if 'focus_active' not in st.session_state:
    st.session_state.focus_active = False

st.set_page_config(page_title="ZenDesk", page_icon="🧘", layout="centered")

st.title("🧘 ZenDesk: Productivity Hub")
st.markdown("Eliminate digital clutter and reclaim your focus.")

# Ensure beautiful styling
st.markdown("""
<style>
    div.stButton > button:first-child {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        transition: 0.3s;
    }
    div.stButton > button:first-child:hover {
        background-color: #45a049;
        transform: scale(1.05);
    }
</style>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["🔒 Focus Mode", "🧹 Smart Declutter"])

with tab1:
    st.header("Deep Work Session")
    st.write("When activated, ZenDesk monitors and automatically terminates distracting apps.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Controls")
        if not st.session_state.focus_active:
            if st.button("▶ Start Focus Mode", key="start_focus"):
                st.session_state.focus_manager.start_focus_session()
                st.session_state.focus_active = True
                st.rerun()
        else:
            if st.button("⏹ Stop Focus", key="stop_focus"):
                st.session_state.focus_manager.stop_focus_session()
                st.session_state.focus_active = False
                st.rerun()
                
        if st.session_state.focus_active:
            st.success("Focus Mode is Active. Monitoring in background...")
    
    with col2:
        st.subheader("Distraction List")
        current_apps = st.session_state.focus_manager.blocked_apps
        
        # Display as a pill/badge design using markdown
        badges = " ".join([f"`{app}`" for app in current_apps])
        st.markdown(badges)
        
        new_app = st.text_input("Add app to block (e.g. reddit, telegram)")
        if st.button("Add to blocklist"):
            st.session_state.focus_manager.add_app_to_block(new_app)
            st.rerun()

    st.subheader("Session Logs")
    logs = st.session_state.focus_manager.get_logs()
    if logs:
        for log in logs[-5:]: # Show last 5 logs
            st.info(log)
    else:
        st.write("No events recorded yet.")


with tab2:
    st.header("Semantic File Organizer")
    st.write("Select a messy directory. ZenDesk will read your files and sort them based on what's *inside* them.")
    
    target_folder = st.text_input("Enter Folder Path (e.g., C:/Users/YourName/Downloads)", "")
    
    if st.button("✨ Organize Folder"):
        if not target_folder or not os.path.isdir(target_folder):
            st.error("Please enter a valid directory path.")
        else:
            with st.spinner("Analyzing and organizing files... This may take a moment."):
                result = organize_folder(target_folder)
                
            if "error" in result:
                st.error(result["error"])
            else:
                st.success("Organization Complete!")
                st.write(f"Processed {len(result['logs'])} items:")
                for log in result['logs']:
                    st.write(f"Moved `{log['file']}` → **{log['category']}**")
