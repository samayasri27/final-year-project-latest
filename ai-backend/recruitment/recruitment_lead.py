import sys, os, asyncio
from pathlib import Path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "internal"))
from nexus.agent.company import get_role

def get_profile():
    return get_role("recruitment_lead")

if __name__ == "__main__":
    profile = get_profile()
    if profile:
        print(f"--- {profile.name} ---")
        print(f"Objective: {profile.description}")
        if profile.skills:
            print(f"Capabilities: {', '.join(profile.skills)}")
        print(f"Status: Proactive - I will scale the workforce if skills are missing.")
