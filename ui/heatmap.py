import plotly.graph_objects as go
import streamlit as st

def render_skills_heatmap(skills_data):
    """
    Skills data format: 
    [{"skill": "Python", "level": "High", "status": "Matched"}]
    """
    if not skills_data:
        st.info("No skills data available for heatmap.")
        return

    skills = [item["skill"] for item in skills_data]
    # Map status to numeric for color coding
    # Matched: 100, Partial: 50, Missing: 0
    status_map = {"Matched": 100, "Partial": 50, "Missing": 0}
    values = [status_map.get(item["status"], 0) for item in skills_data]
    levels = [item["level"] for item in skills_data]

    fig = go.Figure(data=go.Heatmap(
        z=[values],
        x=skills,
        y=["Status"],
        colorscale=[[0, '#ef4444'], [0.5, '#f59e0b'], [1.0, '#10b981']],
        showscale=False,
        text=[[f"{item['status']} (Level: {item['level']})" for item in skills_data]],
        hoverinfo="text+x"
    ))

    fig.update_layout(
        title="🔥 Skills Gap Analysis",
        height=250,
        margin=dict(l=20, r=20, t=60, b=20),
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="white")
    )

    st.plotly_chart(fig, use_container_width=True)
