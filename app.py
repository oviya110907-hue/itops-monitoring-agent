import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_system_health, get_top_processes

load_dotenv()
client = genai.Client()

st.set_page_config(page_title="IT Ops Monitoring Agent", page_icon="🛡️", layout="wide")

st.title("🛡️ Autonomous IT Operations Monitoring App")
st.caption("Real-time System Telemetry & AI Incident Diagnosis")

with open("runbook.md", "r") as f:
    runbook_content = f.read()

# Live Telemetry Metrics Row
health = get_system_health()
col1, col2, col3 = st.columns(3)
col1.metric("CPU Usage", f"{health['cpu_percent']}%")
col2.metric("Memory Usage", f"{health['memory_percent']}%")
col3.metric("Disk Usage", f"{health['disk_percent']}%")

st.divider()

# Top Processes Table
st.subheader("📊 Live Top Processes")
processes = get_top_processes(limit=5)
st.dataframe(processes, use_container_width=True)

st.divider()

# AI Agent Section
st.subheader("🤖 AI Root-Cause Diagnosis")
if st.button("🚀 Run Full AI Health Audit", type="primary"):
    with st.spinner("Agent is inspecting system metrics against runbook..."):
        system_instruction = f"""
        You are an autonomous IT Operations Monitoring Agent.
        Follow this runbook strictly when inspecting systems:
        {runbook_content}
        Use your tools to inspect system metrics first. If any threshold is breached, inspect the top processes to find the root cause.
        """
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Perform a full system health audit right now and report findings.",
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                tools=[get_system_health, get_top_processes],
                temperature=0.2,
            ),
        )
        st.markdown(response.text)
