"""
ssv_version_marketing_mission.py
----------------------------------
Kiro-fixed version of marketing_mission.py — with REAL Gemini AI output

KEY FIXES:
  1. Removed hardcoded GMAIL_USER fallback — reads purely from .env
  2. dotenv loaded via __file__ so it works from any directory
  3. google_bridge path uses __file__ — not os.getcwd() (was the doc bug)
  4. Gemini AI generates REAL intel bullets and twitter draft (not hardcoded)
  5. Full report (intel + twitter draft) written to Doc, Sheet, Telegram, Email
  6. All errors print the real exception — no silent failures
"""

import asyncio
import os
import sys
import time
import smtplib
import requests
from email.mime.text import MIMEText
from pathlib import Path
from dotenv import load_dotenv

# ── Load .env from project root ──────────────────────────────────────────────
_PROJECT_ROOT = Path(__file__).parent.parent.parent
load_dotenv(dotenv_path=_PROJECT_ROOT / ".env")

# ── Google bridge — path anchored to __file__, not cwd ───────────────────────
sys.path.insert(0, str(_PROJECT_ROOT / "ai-backend" / "internal"))
try:
    import google_bridge
    REAL_GOOGLE = True
    # print(f"[google_bridge] loaded ✅")
except ImportError as e:
    REAL_GOOGLE = False
    print(f"[google_bridge] import failed: {e}")

# ── Config — all from .env ────────────────────────────────────────────────────
GEMINI_KEY   = os.environ.get("GEMINI_API_KEY")
GMAIL_USER   = os.environ.get("GMAIL_USER")
GMAIL_PASS   = os.environ.get("GMAIL_APP_PASSWORD")
BOT_TOKEN    = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID      = os.environ.get("TELEGRAM_CHAT_ID")
NOTIFY_EMAIL = os.environ.get("NOTIFY_EMAIL", GMAIL_USER)

DOC_ID   = "1i0WALEtdAEG3GF_Lr9pyGJeObc-BMVDDiZ2iJVBvLRc"
SHEET_ID = "1ZbwaxFviCHIEycaie1OfM3i_lDCFnBM15WRWuy6Z_G0"

# ── ANSI colours ──────────────────────────────────────────────────────────────
BLUE  = "\033[94m"
GREEN = "\033[92m"
RED   = "\033[91m"
BOLD  = "\033[1m"
END   = "\033[0m"


def _check_env():
    missing = [v for v in ["GMAIL_USER", "GMAIL_APP_PASSWORD", "TELEGRAM_BOT_TOKEN",
                            "TELEGRAM_CHAT_ID", "GEMINI_API_KEY"] if not os.environ.get(v)]
    if missing:
        print(f"{RED}⚠️  Missing env vars: {', '.join(missing)}{END}\n")


async def gemini(prompt: str, fallback: str) -> str:
    """Call Gemini 2.0 Flash and return the text response."""
    if not GEMINI_KEY:
        print(f"{RED}⚠️  GEMINI_API_KEY not set — using fallback text.{END}")
        return fallback
    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        f"models/gemini-2.0-flash:generateContent?key={GEMINI_KEY}"
    )
    try:
        resp = requests.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=20
        )
        if resp.ok:
            return resp.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
        else:
            print(f"{RED}⚠️  Gemini API {resp.status_code}: {resp.text[:200]}{END}")
            return fallback
    except Exception as e:
        print(f"{RED}⚠️  Gemini exception: {e}{END}")
        return fallback


async def run_marketing_mission():
    print(f"\n{BOLD}{BLUE}=========================================================={END}")
    print(f"{BOLD}{BLUE}       NEXUS AI: MARKETING & RESEARCH MISSION             {END}")
    print(f"{BOLD}{BLUE}=========================================================={END}\n")

    _check_env()

    topic     = "Future of AI Agents in 2025"
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    # ── [1/5] Gemini Market Intelligence ─────────────────────────────────────
    print(f"{BOLD}[1/5] Phase 1: Market Intelligence (Gemini Research Agent){END}")
    print(f"Spawning Gemini Research Agent for: '{topic}'...")

    intel_bullets = await gemini(
        prompt=(
            f"You are a market research analyst. Research 3 key trends for '{topic}'. "
            f"Return exactly 3 bullet points, each starting with '•'. Be concise and specific."
        ),
        fallback=(
            "• Autonomous Agent Swarms are replacing single-model pipelines\n"
            "• Multimodal reasoning (text + vision + code) becoming standard\n"
            "• Edge-deployed AI agents reducing latency for real-time decisions"
        )
    )
    print(f"{GREEN}✅ Gemini Intelligence Gathered:{END}")
    print(intel_bullets)

    # ── [3/5] Gemini Twitter Draft ────────────────────────────────────────────
    print(f"\n{BOLD}[3/5] Phase 3: Social Impact Strategy (Gemini PR Agent){END}")
    print("Gemini PR Agent is drafting the viral announcement...")

    twitter_draft = await gemini(
        prompt=(
            f"You are a viral social media strategist. Based on this research:\n{intel_bullets}\n\n"
            f"Write a punchy Twitter/X post about '{topic}' for Nexus AI. "
            f"Max 280 chars. Include exactly 3 hashtags. Use 1-2 emojis. Be bold and exciting."
        ),
        fallback=(
            f"The future is Agentic! 🚀\n\n"
            f"Our research on '{topic}' is live. Nexus AI is leading the charge.\n\n"
            f"#AIAgents #NexusAI #Innovation"
        )
    )
    print(f"Twitter Draft:\n{BOLD}\"{twitter_draft}\"{END}")
    print(f"{GREEN}✅ Social strategy finalized.{END}")

    # ── [2/5] Google Workspace Sync — full AI report ──────────────────────────
    print(f"\n{BOLD}[2/5] Phase 2: Professional Documentation (Workspace Sync){END}")
    print("Marketing Manager is syncing full AI report to Google Workspace...")

    doc_content = (
        f"{'='*50}\n"
        f"NEXUS AI — MARKETING MISSION REPORT\n"
        f"{'='*50}\n"
        f"Timestamp  : {timestamp}\n"
        f"Topic      : {topic}\n"
        f"Status     : Autonomous Analysis Complete\n\n"
        f"--- MARKET INTELLIGENCE (Gemini AI) ---\n"
        f"{intel_bullets}\n\n"
        f"--- TWITTER / SOCIAL DRAFT (Gemini AI) ---\n"
        f"{twitter_draft}\n\n"
        f"--- ASSETS ---\n"
        f"Doc   : https://docs.google.com/document/d/{DOC_ID}/edit\n"
        f"Sheet : https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit\n"
        f"{'='*50}\n\n"
    )

    if REAL_GOOGLE:
        try:
            doc_ok   = google_bridge.update_google_doc(DOC_ID, doc_content)
            sheet_ok = google_bridge.update_google_sheet(
                SHEET_ID,
                [timestamp, topic, "SUCCESS",
                 intel_bullets.replace("\n", " | "),
                 twitter_draft.replace("\n", " | ")]
            )
            await asyncio.sleep(3)
            if doc_ok:   print(f"{GREEN}✅ Google Doc Live Sync: SUCCESS{END}")
            else:        print(f"{RED}⚠️  Google Doc update returned False{END}")
            if sheet_ok: print(f"{GREEN}✅ Google Sheet Live Sync: SUCCESS{END}")
            else:        print(f"{RED}⚠️  Google Sheet update returned False{END}")
        except Exception as e:
            print(f"{RED}⚠️  Google Workspace error: {e}{END}")
    else:
        print(f"{RED}⚠️  Google Workspace skipped — google_bridge not loaded{END}")

    print(f"{GREEN}✅ Doc:   https://docs.google.com/document/d/{DOC_ID}/edit{END}")
    print(f"{GREEN}✅ Sheet: https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit{END}")

    # ── [4/5] Telegram ────────────────────────────────────────────────────────
    print(f"\n{BOLD}[4/5] Phase 4: Internal Synchronization (Telegram){END}")
    print("Uploading AI Research Summary to Executive Channel...")
    await asyncio.sleep(2)

    if BOT_TOKEN and CHAT_ID:
        try:
            t_msg = (
                f"✅ Nexus CEO: Marketing Research Complete!\n\n"
                f"📌 Topic: {topic}\n\n"
                f"🤖 Gemini Intel:\n{intel_bullets}\n\n"
                f"🐦 Twitter Draft:\n{twitter_draft}\n\n"
                f"📄 Doc: https://docs.google.com/document/d/{DOC_ID}/edit"
            )
            resp = requests.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                json={"chat_id": CHAT_ID, "text": t_msg},
                timeout=10
            )
            if resp.ok:
                print(f"{GREEN}✅ Telegram delivered "
                      f"(message_id={resp.json().get('result', {}).get('message_id')}).{END}")
            else:
                print(f"{RED}⚠️  Telegram {resp.status_code}: {resp.text}{END}")
        except Exception as e:
            print(f"{RED}⚠️  Telegram exception: {e}{END}")
    else:
        print(f"{RED}⚠️  Telegram skipped — BOT_TOKEN or CHAT_ID not set{END}")

    # ── [5/5] Email ───────────────────────────────────────────────────────────
    print(f"\n{BOLD}[5/5] Phase 5: Strategic Reporting (Email){END}")
    print("CEO is sending the final AI intelligence report...")
    await asyncio.sleep(2)

    if GMAIL_USER and GMAIL_PASS:
        try:
            body = (
                f"NEXUS AI — MARKETING MISSION REPORT\n"
                f"{'='*40}\n"
                f"Timestamp : {timestamp}\n"
                f"Topic     : {topic}\n\n"
                f"GEMINI MARKET INTELLIGENCE:\n{intel_bullets}\n\n"
                f"GEMINI TWITTER DRAFT:\n{twitter_draft}\n\n"
                f"ASSETS:\n"
                f"- Doc   : https://docs.google.com/document/d/{DOC_ID}/edit\n"
                f"- Sheet : https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit"
            )
            msg = MIMEText(body)
            msg["Subject"] = f"Nexus Marketing Intel: {topic}"
            msg["From"]    = f"Nexus CEO <{GMAIL_USER}>"
            msg["To"]      = NOTIFY_EMAIL

            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
                s.login(GMAIL_USER, GMAIL_PASS)
                s.send_message(msg)
            print(f"{GREEN}✅ Email sent to {NOTIFY_EMAIL}.{END}")
        except smtplib.SMTPAuthenticationError:
            print(f"{RED}⚠️  Gmail auth failed — check GMAIL_APP_PASSWORD in .env{END}")
        except Exception as e:
            print(f"{RED}⚠️  Email exception: {e}{END}")
    else:
        print(f"{RED}⚠️  Email skipped — GMAIL_USER or GMAIL_APP_PASSWORD not set{END}")

    print(f"\n{BOLD}{BLUE}=========================================================={END}")
    print(f"{BOLD}{BLUE}                     MISSION COMPLETE                       {END}")
    print(f"{BOLD}{BLUE}=========================================================={END}\n")


if __name__ == "__main__":
    asyncio.run(run_marketing_mission())
