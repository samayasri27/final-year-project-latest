import sys
import os
import asyncio
from pathlib import Path
from loguru import logger

# Add internal directory to access the core engine
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "internal"))

try:
    from nexus import Nexus
    from nexus.agent.hook import AgentHook, AgentHookContext
    from nexus.agent.company import get_role
except ImportError as e:
    print(f"Error: Could not import Nexus core. {e}")
    sys.exit(1)

class TerminalHook(AgentHook):
    """A lifecycle hook to print progress and logs directly to the terminal."""
    async def before_execute_tools(self, context: AgentHookContext) -> None:
        for tool_call in context.tool_calls:
            print(f"  [DELEGATING] {tool_call.name} -> {tool_call.arguments.get('role', 'generic agent')}")

async def start_nexus_manager():
    """Initialize and run the Nexus CEO Agent in interactive mode."""
    print("\n" + "="*50)
    print("NEXUS CORPORATE OS - STRATEGIC COMMAND")
    print("="*50)

    # Show CEO Profile & Skills
    profile = get_role("ceo")
    if profile:
        print(f"\nCEO: {profile.name}")
        print(f"FOCUS: {profile.description}")
        print(f"POWERS: {', '.join(profile.skills)}")
    
    # Initialize Nexus using current directory as workspace and specific config.json
    bot = Nexus.from_config(
        config_path=os.path.join(os.path.dirname(__file__), "..", "config.json"),
        workspace="."
    )
    hook = TerminalHook()

    print("\nCEO is online. Enter a task for the company or 'exit' to quit.")
    
    while True:
        try:
            task = input("\n[CEO Command] > ").strip()
            if task.lower() in ["exit", "quit"]:
                print("Shutting down corporate operations...")
                break
            if not task:
                continue

            print(f"\n[ANALYZING] CEO is planning: {task}")
            
            # Execute the task
            result = await bot.run(task, hooks=[hook])
            
            print("\n" + "-"*30)
            print("CEO FINAL RESPONSE:")
            print(result.content)
            print("-"*30)

        except KeyboardInterrupt:
            break
        except Exception as e:
            logger.error(f"Error in CEO command loop: {e}")
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Configure logging to show Nexus internal logs in the terminal
    logger.remove()
    logger.add(sys.stderr, level="INFO", format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{message}</cyan>")
    
    asyncio.run(start_nexus_manager())
