# 🔍 ResumeIntel Nexus: Deep Resume Intelligence

ResumeIntel Nexus is a specialized AI-powered application for single-resume intelligence. Powered by **Groq** and **Llama 3.3**, it provides interactive skills gap heatmaps, actionable improvement feedback, and a contextual chat sidecar. Bridge the gap between JD requirements and candidate profiles with local persistence and high-performance analysis.

## ✨ Features
- **🔥 Skills Gap Heatmap**: Color-coded visualization of candidate alignment with JD requirements.
- **📈 Actionable Feedback**: AI-generated suggestions for candidate improvement.
- **💬 Resume Chat Sidecar**: Interactive Q&A for specific details about the document.
- **📚 SQLite Persistence**: Automatically saves every analysis for historical review.
- **⚡ Pro-Speed**: Powered by Groq's high-performance inference engine.

## 🛠️ Quick Start
1. **Clone & Install**:
   ```bash
   git clone https://github.com/Divyanshi018572/ResumeIntel-Nexus.git
   cd ResumeIntel-Nexus
   pip install -r requirements.txt
   ```
2. **Configure**:
   Add your `GROQ_API_KEY` to a `.env` file.
3. **Run**:
   ```bash
   streamlit run app.py
   ```

## 📂 Structure
- `core/`: Intelligence logic, PDF parsing, and SQL management.
- `ui/`: Dashboard components, CSS, and Heatmap visualization.
- `data/`: Local SQLite database storage.
