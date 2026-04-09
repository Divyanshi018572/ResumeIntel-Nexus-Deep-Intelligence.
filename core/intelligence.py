import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)

def analyze_resume(resume_text, job_description, model="llama-3.3-70b-versatile"):
    """
    Analyzes a single resume against a JD and returns a JSON structure 
    for heatmap and feedback.
    """
    client = get_groq_client()
    if not client:
        return {"error": "Groq API Key missing"}

    prompt = f"""
    You are an expert HR Analyst. Analyze the following resume against the job description.
    
    RESUME:
    {resume_text[:2000]}
    
    JOB DESCRIPTION:
    {job_description[:1000]}
    
    Output your analysis in EXPLICIT JSON format with these exact keys:
    1. "score": (Integer 0-100)
    2. "summary": (2-3 sentence overview)
    3. "skills_analysis": [
        {{"skill": "Skill Name", "level": "High/Medium/Low", "status": "Matched/Partial/Missing"}}
    ]
    4. "improvement_points": ["Point 1", "Point 2", "Point 3"]

    Only return the JSON object.
    """

    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=model,
            response_format={ "type": "json_object" }
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": str(e)}

def chat_with_resume(resume_text, question, chat_history, model="llama-3.3-70b-versatile"):
    """
    Conversational RAG layer for a specific resume.
    """
    client = get_groq_client()
    if not client:
        return "Error: API key missing", []

    system_msg = f"You are an AI assistant analyzing a specific candidate's resume. Answer based ONLY on this text:\n\n{resume_text}"
    
    messages = [{"role": "system", "content": system_msg}]
    for chat in chat_history:
        messages.append(chat)
    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(
            messages=messages,
            model=model
        )
        answer = response.choices[0].message.content
        return answer
    except Exception as e:
        return f"Error: {str(e)}"
