import sys
import os
import subprocess
from pathlib import Path
from dotenv import load_dotenv

# Explicitly load .env
load_dotenv()

def test_sync():
    print("\n🔍 --- NEXUS GOOGLE SYNC DEBUGGER ---")
    
    sync_script = "ai-backend/scratch/integration_tests/sync_google.py"
    test_topic = "DEBUG TEST: System Pulse 2026"
    
    if not os.path.exists(sync_script):
        print(f"❌ Error: {sync_script} not found!")
        return

    # Pass the current environment (including .env vars) to the subprocess
    env = os.environ.copy()

    print(f"📡 Sending test signal: '{test_topic}'")
    print("⏳ Executing background sync...")
    
    result = subprocess.run([sys.executable, sync_script, test_topic], 
                            capture_output=True, text=True, env=env)
    
    if "SUCCESS" in result.stdout:
        print("✅ Sync Script reported SUCCESS.")
        print("\n--- SCRIPT OUTPUT ---")
        print(result.stdout)
        print("----------------------")
        print("\n🚀 ACTION: Please check your Google Doc/Sheet now.")
    else:
        print("❌ Sync Script FAILED or reported an Error.")
        print("\n--- SCRIPT OUTPUT/ERRORS ---")
        print(result.stdout)
        print(result.stderr)
        print("----------------------")
        print("\n💡 TIP: If you see 'Error: GOOGLE_APPLICATION_CREDENTIALS_JSON not found',")
        print("make sure the key is correctly set in your .env file.")

if __name__ == "__main__":
    test_sync()
