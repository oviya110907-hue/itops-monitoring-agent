import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import get_system_health, get_top_processes

load_dotenv()
client = genai.Client()

with open("runbook.md", "r") as f:
    runbook_content = f.read()

system_instruction = f"""
You are an autonomous IT Operations Monitoring Agent.
Follow this runbook strictly when inspecting systems:

{runbook_content}

Use your tools to inspect system metrics first. If any threshold is breached, inspect the top processes to find the root cause.
"""

def run_health_check():
    print("🔍 Running IT Ops Agent diagnostic check...\n")
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Perform a full system health audit right now and report findings.",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            tools=[get_system_health, get_top_processes],
            temperature=0.2,
        ),
    )
    print(response.text)

if __name__ == "__main__":
    run_health_check()
