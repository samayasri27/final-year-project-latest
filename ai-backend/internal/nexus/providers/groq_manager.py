import os
import random
from pathlib import Path

class GroqKeyManager:
    """Manages rotation and allocation of Groq API keys to avoid rate limits."""
    
    def __init__(self, config_path: str | Path | None = None):
        from dotenv import load_dotenv
        
        # Load environment from provided path or current .env
        env_path = Path(config_path).parent / ".env" if config_path else Path(".env")
        if env_path.exists():
            load_dotenv(dotenv_path=env_path)
            
        self.keys = []
        for i in range(1, 7):
            key = os.environ.get(f"GROQ_API_KEY_{i}")
            if key and "your_groq_key" not in key:
                self.keys.append(key)
        
        # Add the standard key as well
        standard_key = os.environ.get("GROQ_API_KEY")
        if standard_key and standard_key not in self.keys:
            self.keys.append(standard_key)

    def get_key_for_department(self, department_name: str) -> str:
        """Assigns a specific key to a department to distribute load."""
        if not self.keys:
            return os.environ.get("GROQ_API_KEY") or "no-key"
        
        # Use a hash of the department name to consistently pick a key
        idx = hash(department_name or "default") % len(self.keys)
        return self.keys[idx]

    def get_random_key(self) -> str:
        if not self.keys:
            return os.environ.get("GROQ_API_KEY") or "no-key"
        return random.choice(self.keys)

