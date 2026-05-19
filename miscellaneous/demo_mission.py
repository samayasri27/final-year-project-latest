import sys
import os
import asyncio
from pathlib import Path
from loguru import logger

# Add internal directory to access the core engine
sys.path.append(os.path.join(os.path.dirname(__file__), "ai-backend", "internal"))

try:
    from nexus import Nexus
    from nexus.agent.hook import AgentHook, AgentHookContext
except ImportError as e:
    print(f"Error: Could not import Nexus core. {e}")
    sys.exit(1)

class AutonomousDemoHook(AgentHook):
    """A hook to track autonomous progress for the presentation."""
    
    async def before_iteration(self, context: AgentHookContext):
        # Pace the requests to avoid Gemini Free Tier rate limit (20 req/min)
        # Sleeping 3.5 seconds per turn ensures we never exceed ~17 requests per minute.
        await asyncio.sleep(3.5)
        
    async def before_execute_tools(self, context: AgentHookContext):
        for tool_call in context.tool_calls:
            print(f"\n[AUTONOMOUS ACTION] Executing: {tool_call.name} with args: {tool_call.arguments}")
            if tool_call.name == "spawn":
                print(f"  --> DELEGATING MISSION TO: {tool_call.arguments.get('role', 'Agent')}")
            elif tool_call.name == "jira":
                print(f"  --> UPDATING AGILE BOARD (Jira)")
            elif tool_call.name == "github":
                print(f"  --> CODEBASE ANALYSIS (GitHub)")

async def run_presentation():
    print("\n" + "="*60)
    print("NEXUS CORPORATE OS - AUTONOMOUS DEMO MODE")
    print("="*60)
    print("\n[SYSTEM] Initializing Master Orchestrator (CEO)...")
    
    bot = Nexus.from_config(
        config_path=os.path.join(os.path.dirname(__file__), "ai-backend", "config.json"),
        workspace="."
    )
    hook = AutonomousDemoHook()

    master_objective = (
        "CEO, execute the Ultimate Full-Cycle Demo Mission. We need a new Landing Page for our Nexus AI project. "
        "Showcase our full corporate intelligence by following these steps:\n"
        "1. JIRA: Create a 'Landing Page Development' ticket in Jira and assign it a high priority.\n"
        "2. FRONTEND: Delegate to the Frontend Engineer. Instruct them to write the `index.html` code, and use the 'exec' tool to run: `git checkout -b feature/landing-page`, `git add index.html`, `git commit -m \"Add autonomous landing page\"`, and `git push -u origin feature/landing-page`.\n"
        "3. DEPLOY: Delegate to the DevOps Engineer to deploy the new code using Vercel (use `vercel --prod --yes --token $VERCEL_TOKEN`).\n"
        "4. REPORT: Once the deployment is live, send me a Telegram message containing the live Vercel URL."
    )

    print("\n[PRESENTATION] Starting Corporate Mission...")
    print(f"MISSION: {master_objective}")
    print("\n" + "-"*60)
    print("WATCH THE AUTONOMOUS DELEGATION FLOW BELOW:")
    print("-"*60)

    # This will run until the mission is complete (multiple iterations)
    result = await bot.run(master_objective, hooks=[hook])

    print("\n" + "="*60)
    print("MISSION ACCOMPLISHED")
    print("="*60)
    print(f"\nFINAL CEO SUMMARY:\n{result.content}")
    print("\n" + "-"*60)

if __name__ == "__main__":
    # Clean logging for the demo
    logger.remove()
    logger.add(sys.stderr, level="ERROR") # Hide internal noise, only show our custom print statements
    
    asyncio.run(run_presentation())
