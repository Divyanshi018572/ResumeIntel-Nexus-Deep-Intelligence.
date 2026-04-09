import streamlit as st
import os
from dotenv import load_dotenv
from core.parser import extract_text_from_pdf
from core.intelligence import analyze_resume, chat_with_resume
from core.data_manager import init_db, save_report, get_all_reports, get_report_by_id
from ui.heatmap import render_skills_heatmap

# Page Config
st.set_page_config(
    page_title="ResumeIntel Nexus",
    page_icon="🧠",
    layout="wide"
)

# Load CSS
def load_css(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css("ui/assets/styles.css")

# Initialize
init_db()
load_dotenv()

# Header
st.markdown("<h1 style='text-align: center;'>🧠 ResumeIntel Nexus — Deep Intelligence</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8;'>Analyze. Visualize. Chat. All in one place.</p>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
    st.title("Nexus Control")
    
    app_mode = st.radio("Choose Mode", ["New Analysis", "Saved Reports"])
    
    st.divider()
    st.subheader("🤖 Model Configuration")
    selected_model = st.selectbox(
        "Groq Model",
        ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
    )
    
    if not os.getenv("GROQ_API_KEY"):
        st.error("GROQ_API_KEY missing in .env")

if app_mode == "New Analysis":
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.subheader("📑 Submission")
        candidate_name = st.text_input("Candidate Name", placeholder="e.g. John Doe")
        jd_title = st.text_input("Job Title", placeholder="e.g. Senior Data Scientist")
        job_description = st.text_area("Paste Job Description", height=250)
        uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
        
        analyze_btn = st.button("🚀 Run Deep Analysis", type="primary")

    with col2:
        if analyze_btn and uploaded_file and job_description:
            with st.spinner("Analyzing profile..."):
                resume_text = extract_text_from_pdf(uploaded_file)
                analysis = analyze_resume(resume_text, job_description, selected_model)
                
                if "error" in analysis:
                    st.error(f"Analysis failed: {analysis['error']}")
                else:
                    # Store in session state
                    st.session_state.current_analysis = analysis
                    st.session_state.current_resume = resume_text
                    
                    # Save to DB
                    save_report(candidate_name, jd_title, analysis, resume_text)
                    st.success("Report Generated & Saved!")
        
        if "current_analysis" in st.session_state:
            analysis = st.session_state.current_analysis
            
            # Displays
            st.metric("Overall Match Score", f"{analysis['score']}%")
            
            # Summary
            st.info(f"**Executive Summary:**\n{analysis['summary']}")
            
            # Heatmap
            render_skills_heatmap(analysis['skills_analysis'])
            
            # Improvement Points
            with st.expander("📈 Actionable Improvement Points", expanded=True):
                for point in analysis['improvement_points']:
                    st.write(f"- {point}")
            
            # Chat Sidecar
            st.divider()
            st.subheader("💬 Chat with Resume")
            if "chat_history" not in st.session_state:
                st.session_state.chat_history = []
            
            # Prior Chat
            for msg in st.session_state.messages if "messages" in st.session_state else []:
                with st.chat_message(msg["role"]):
                    st.write(msg["content"])

            if user_query := st.chat_input("Ask about this candidate..."):
                with st.chat_message("user"):
                    st.write(user_query)
                
                with st.chat_message("assistant"):
                    with st.spinner("Scanning..."):
                        response = chat_with_resume(
                            st.session_state.current_resume, 
                            user_query, 
                            st.session_state.chat_history,
                            selected_model
                        )
                        st.write(response)
                
                st.session_state.chat_history.append({"role": "user", "content": user_query})
                st.session_state.chat_history.append({"role": "assistant", "content": response})

else:
    st.subheader("📚 Historical Analysis")
    reports = get_all_reports()
    
    if not reports:
        st.info("No saved reports found. Run a new analysis to see them here!")
    else:
        for rid, name, title, ts in reports:
            with st.expander(f"{name} — {title} ({ts[:16]})"):
                if st.button(f"Load Report #{rid}", key=f"btn_{rid}"):
                    data = get_report_by_id(rid)
                    st.session_state.current_analysis = data["analysis"]
                    st.session_state.current_resume = data["resume_text"]
                    st.rerun()
