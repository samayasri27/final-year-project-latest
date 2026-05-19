import asyncio
import os
import sys
import subprocess
import requests
import time
import smtplib
import re
import json
from email.mime.text import MIMEText
from pathlib import Path
from dotenv import load_dotenv

# Load credentials
load_dotenv()

# NEXUS_ROOT setup
NEXUS_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(NEXUS_ROOT / "internal"))

# CONFIG
GEMINI_KEY = os.environ.get("GEMINI_API_KEY")
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
GMAIL_USER = os.environ.get("GMAIL_USER")
GMAIL_PASS = os.environ.get("GMAIL_APP_PASSWORD")

async def send_real_email(to_email, body):
    if not GMAIL_USER or not GMAIL_PASS:
        return False
    try:
        clean_email = to_email.strip().replace("<", "").replace(">", "")
        msg = MIMEText(body)
        msg['Subject'] = "Nexus AI: CEO Autonomous Action"
        msg['From'] = GMAIL_USER
        msg['To'] = clean_email
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(GMAIL_USER, GMAIL_PASS)
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"Gmail Error: {e}")
        return False

async def get_gemini_response(prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_KEY}"
    headers = {'Content-Type': 'application/json'}
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        response = requests.post(url, headers=headers, json=data)
        res_json = response.json()
        if 'candidates' in res_json:
            return res_json['candidates'][0]['content']['parts'][0]['text']
        return f"ERROR|{res_json.get('error', {}).get('message', 'AI Error')}"
    except Exception as e:
        return f"ERROR|{str(e)}"

async def run_mission_background(mission_script, input_data=None):
    """Runs a mission script as a subprocess and captures output."""
    try:
        cmd = [sys.executable, mission_script]
        process = subprocess.Popen(
            cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, 
            text=True, env={**os.environ, "PYTHONPATH": str(NEXUS_ROOT / "internal")}
        )
        if input_data:
            process.stdin.write(f"{input_data}\n")
            process.stdin.flush()
        
        # We don't wait for the whole thing to avoid blocking the listener
        return True
    except Exception as e:
        print(f"Mission Launch Error: {e}")
        return False

async def process_command(text, chat_id):
    print(f"🧠 Analyzing CEO Command: {text}")
    
    # 1. TRIGGER MISSIONS BASED ON KEYWORDS
    lower_text = text.lower()
    
    # TRIGGER: MARKETING MISSION
    if "research" in lower_text or "marketing" in lower_text:
        topic = text.split("research")[-1].strip() or "AI Trends 2025"
        print(f"🚀 Launching Marketing Mission for: {topic}")
        success = await run_mission_background("ai-backend/scratch/integration_tests/marketing_mission.py", topic)
        return f"✅ Nexus CEO: Marketing Mission Initialized for '{topic}'. Agents are now updating Google Workspace."

    # TRIGGER: PRODUCT MISSION
    if "deploy" in lower_text or "product" in lower_text:
        print("🚀 Launching Product Engineering Mission...")
        success = await run_mission_background("ai-backend/scratch/integration_tests/master_demo_flow.py")
        return "✅ Nexus CEO: Product Engineering Mission Initialized. Jira -> GitHub -> Vercel loop active."

    # 2. TRIGGER: EMAIL ACTION (GEMINI POWERED)
    prompt = f"""
    Command: "{text}"
    Extract email and message. 
    Format: EMAIL|MESSAGE. If not an email command, say IGNORE.
    """
    ai_output = await get_gemini_response(prompt)
    
    if ai_output and "|" in ai_output and "IGNORE" not in ai_output:
        parts = ai_output.strip().split("|", 1)
        target_email = parts[0].strip()
        message = parts[1].strip()
        if "@" in target_email:
            success = await send_real_email(target_email, message)
            return f"✅ Nexus CEO: Email dispatched to {target_email}."
            
    return "🛰️ Nexus System Listening... (Keywords: 'Research', 'Deploy', 'Email')"

async def start_listening():
    print("\n===========================================")
    print("NEXUS UNIFIED COMMAND CENTER (GEMINI 2.0)")
    print("===========================================")
    print("CEO Channel: ACTIVE")
    
    last_update_id = -1
    requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates")

    while True:
        try:
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates?offset={last_update_id + 1}&timeout=30"
            response = requests.get(url).json()
            if response["ok"]:
                for update in response["result"]:
                    last_update_id = update["update_id"]
                    if "message" in update and "text" in update["message"]:
                        msg_text = update["message"]["text"]
                        chat_id = update["message"]["chat"]["id"]
                        print(f"\n📥 CEO CMD: {msg_text}")
                        reply = await process_command(msg_text, chat_id)
                        requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data={"chat_id": chat_id, "text": reply})
            await asyncio.sleep(0.5)
        except Exception as e:
            await asyncio.sleep(2)

if __name__ == "__main__":
    import logging; logging.getLogger().setLevel(logging.CRITICAL)
    asyncio.run(start_listening())
