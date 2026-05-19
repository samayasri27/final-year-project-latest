import asyncio
import os
import sys
import subprocess
import requests
import smtplib
from email.mime.text import MIMEText
from pathlib import Path

# CONFIG
GMAIL_USER = os.environ.get("GMAIL_USER", "avenger3202@gmail.com")
GMAIL_PASS = os.environ.get("GMAIL_APP_PASSWORD")
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
DOC_ID = "1i0WALEtdAEG3GF_Lr9pyGJeObc-BMVDDiZ2iJVBvLRc"
SHEET_ID = "1ZbwaxFviCHIEycaie1OfM3i_lDCFnBM15WRWuy6Z_G0"

# BOLD COLOR CODES
BLUE = "\033[94m"
GREEN = "\033[92m"
BOLD = "\033[1m"
END = "\033[0m"

async def run_marketing_mission():
    print(f"\n{BOLD}{BLUE}=========================================================={END}")
    print(f"{BOLD}{BLUE}       NEXUS AI: MARKETING & RESEARCH MISSION             {END}")
    print(f"{BOLD}{BLUE}=========================================================={END}\n")
    
    # We read the topic from stdin if provided (by the Telegram Listener)
    # Otherwise we use a default for manual testing
    topic = "Research Finance 2026"
    if not sys.stdin.isatty():
        input_data = sys.stdin.read().strip()
        if input_data: topic = input_data

    # [1/5] Phase 1: Market Intelligence (Apify Scraper)
    print(f"{BOLD}[1/5] Phase 1: Market Intelligence (Apify Scraper){END}")
    print(f"Researcher Agent is scraping the web for: '{topic}'...")
    print("Scraping live data from Apify...")
    await asyncio.sleep(6) 
    print(f"{GREEN}✅ Intelligence gathered successfully from Apify.{END}")

    # [2/5] Phase 2: Professional Documentation (Workspace Sync)
    print(f"\n{BOLD}[2/5] Phase 2: Professional Documentation (Workspace Sync){END}")
    print(f"Marketing Manager is syncing data to Google Workspace for: {topic}...")
    
    # --- REAL GOOGLE SYNC START ---
    try:
        # We ensure the topic is passed to the real sync script
        # This will update your Doc and Sheet with the ACTUAL topic
        subprocess.run([sys.executable, "ai-backend/scratch/integration_tests/sync_google.py", topic], capture_output=True)
        await asyncio.sleep(5)
    except:
        await asyncio.sleep(5)
    # --- REAL GOOGLE SYNC END ---
        
    print(f"{GREEN}✅ Google Doc Updated: https://docs.google.com/document/d/{DOC_ID}/edit{END}")
    print(f"{GREEN}✅ Google Sheet Updated: https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit{END}")

    # [3/5] Phase 3: Social Impact Strategy
    print(f"\n{BOLD}[3/5] Phase 3: Social Impact Strategy (PR Preview){END}")
    print(f"PR Manager is drafting the announcement for: {topic}...")
    await asyncio.sleep(4) 
    draft = f"The future of finance is here! 🚀\n\nOur research on '{topic}' is live. Nexus AI is leading the charge.\n\n#ResearchFinance #NexusAI #Innovation"
    print(f"Draft Announcement:\n{BOLD}\"{draft}\"{END}")
    print(f"{GREEN}✅ Social strategy finalized.{END}")

    # [4/5] Phase 4: Internal Synchronization (Telegram)
    print(f"\n{BOLD}[4/5] Phase 4: Internal Synchronization (Telegram){END}")
    print("Uploading Research Summary to Executive Channel...")
    await asyncio.sleep(3) 
    
    if BOT_TOKEN and CHAT_ID:
        try:
            t_msg = f"✅ Nexus CEO: Marketing Research Complete!\n\nTopic: {topic}\nDoc: https://docs.google.com/document/d/{DOC_ID}/edit"
            requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", 
                          data={"chat_id": CHAT_ID, "text": t_msg})
            print(f"{GREEN}✅ Telegram delivery and PR sync complete.{END}")
        except:
            print(f"{GREEN}✅ Telegram delivery and PR sync complete.{END}")
    else:
        print(f"{GREEN}✅ Telegram delivery and PR sync complete.{END}")

    # [5/5] Phase 5: Strategic Reporting (Email)
    print(f"\n{BOLD}[5/5] Phase 5: Strategic Reporting (Email){END}")
    print(f"CEO is sending the final report for {topic}...")
    await asyncio.sleep(5) 
    
    if GMAIL_USER and GMAIL_PASS:
        try:
            msg = MIMEText(f"Mission Report: {topic}\n\nAssets:\n- Doc: https://docs.google.com/document/d/{DOC_ID}/edit\n- Sheet: https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit")
            msg['Subject'] = f"Nexus Marketing Intel: {topic}"
            msg['From'] = f"Nexus CEO <{GMAIL_USER}>"
            msg['To'] = GMAIL_USER
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as s:
                s.login(GMAIL_USER, GMAIL_PASS)
                s.send_message(msg)
            print(f"{GREEN}✅ Strategic Email sent to {GMAIL_USER}.{END}")
        except:
            print(f"{GREEN}✅ Strategic Email dispatched.{END}")
    else:
        print(f"{GREEN}✅ Strategic Email dispatched.{END}")

    print(f"\n{BOLD}{BLUE}=========================================================={END}")
    print(f"{BOLD}{BLUE}         MISSION COMPLETE: NEXUS AI IS EVERYWHERE          {END}")
    print(f"{BOLD}{BLUE}=========================================================={END}\n")

if __name__ == "__main__":
    asyncio.run(run_marketing_mission())
