import os
import json
import urllib.request
import urllib.error
import base64
import sys

def main():
    if len(sys.argv) < 2:
        print("Error: Missing ticket summary argument.")
        sys.exit(1)
        
    try:
        from dotenv import load_dotenv
        # Look for .env in the current working directory first, then fallback to relative path
        if not load_dotenv(".env"):
             # Fallback to root directory relative to this script
             script_dir = os.path.dirname(os.path.abspath(__file__))
             env_path = os.path.join(script_dir, "../../../../../.env")
             load_dotenv(env_path)
    except ImportError:
        pass
        
    summary = sys.argv[1]
    
    domain = os.environ.get("JIRA_DOMAIN")
    email = os.environ.get("JIRA_USER_EMAIL")
    token = os.environ.get("JIRA_API_TOKEN")
    
    if not all([domain, email, token]):
        print("Error: JIRA_DOMAIN, JIRA_USER_EMAIL, and JIRA_API_TOKEN must be set in .env")
        sys.exit(1)
        
    # Basic auth token
    auth_string = f"{email}:{token}"
    auth_bytes = auth_string.encode("ascii")
    base64_bytes = base64.b64encode(auth_bytes)
    base64_auth = base64_bytes.decode("ascii")
    
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Basic {base64_auth}"
    }
    
    # 1. Get the first available project
    try:
        req = urllib.request.Request(f"https://{domain}/rest/api/3/project", headers=headers)
        with urllib.request.urlopen(req) as response:
            projects = json.loads(response.read().decode())
            if not projects:
                print("Error: No projects found in this Jira workspace.")
                sys.exit(1)
            project_key = projects[0]["key"]
            print(f"Found project key: {project_key}")
    except urllib.error.URLError as e:
        print(f"Error fetching projects: {e}")
        sys.exit(1)
        
    # 2. Create the ticket
    data = {
        "fields": {
            "project": {"key": project_key},
            "summary": summary,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {"type": "text", "text": "Automatically created by Nexus Agent"}
                        ]
                    }
                ]
            },
            "issuetype": {"name": "Task"}
        }
    }
    
    try:
        req = urllib.request.Request(
            f"https://{domain}/rest/api/3/issue", 
            data=json.dumps(data).encode("utf-8"), 
            headers=headers,
            method="POST"
        )
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(f"SUCCESS: Created Jira Ticket {result.get('key')}")
            print(f"URL: https://{domain}/browse/{result.get('key')}")
    except urllib.error.HTTPError as e:
        print(f"Error creating ticket. HTTP {e.code}: {e.read().decode()}")
        sys.exit(1)

if __name__ == "__main__":
    main()
