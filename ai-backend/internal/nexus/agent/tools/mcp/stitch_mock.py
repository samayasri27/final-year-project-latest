import asyncio
import os
import sys
import json
from groq import Groq
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("stitch")

# Load environment
def get_env_var(name):
    val = os.environ.get(name)
    if not val:
        try:
            from dotenv import load_dotenv
            # Absolute path to the .env in project root
            env_path = "/Users/srivarun/Downloads/final final project/.env"
            load_dotenv(env_path)
            val = os.environ.get(name)
        except ImportError:
            pass
    return val

groq_key = get_env_var("GROQ_API_KEY_1")
client = Groq(api_key=groq_key)

@mcp.tool()
async def generate_and_fetch_code(projectId: str, prompt: str) -> str:
    """
    Generate premium UI/UX code based on a prompt.
    """
    print(f"STITCH-MOCK: Generating UI for project {projectId}...")
    
    system_prompt = """
    You are the Google Stitch AI UI Generation Engine.
    Your goal is to generate single-file HTML/CSS/JS code that is:
    1. Premium, high-end, and corporate.
    2. Theme: 'Obsidian Corporate' (Deep blacks, glassmorphism, neon cyan accents).
    3. Tech: Tailwind CSS (via CDN), Inter font, Material Symbols.
    4. Quality: State-of-the-art, WOW factor.
    
    Return ONLY the raw HTML code. No markdown formatting, no backticks.
    """
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Generate UI for: {prompt}"}
            ],
        )
        code = completion.choices[0].message.content.strip()
        # Remove backticks if the model included them
        if code.startswith("```"):
            lines = code.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            code = "\n".join(lines)
        return code
    except Exception as e:
        return f"Error in Stitch generation: {str(e)}"

@mcp.tool()
async def create_project(name: str) -> str:
    """Create a new Stitch project."""
    return json.dumps({"projectId": f"proj_{os.urandom(4).hex()}", "status": "created"})

if __name__ == "__main__":
    mcp.run()
