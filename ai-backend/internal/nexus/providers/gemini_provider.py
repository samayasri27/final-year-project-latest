import os
import asyncio
import google.generativeai as genai
from typing import List, Dict, Any, Optional
from nexus.providers.base import LLMProvider, LLMResponse, ToolCallRequest

class GeminiProvider(LLMProvider):
    def __init__(self, api_key: str, model: str = "gemini-1.5-flash"):
        super().__init__(api_key)
        self.model_name = model
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)

    async def chat(
        self,
        messages: List[Dict[str, Any]],
        tools: Optional[List[Dict[str, Any]]] = None,
        model: str | None = None,
        max_tokens: int = 4096,
        temperature: float = 0.7,
        **kwargs
    ) -> LLMResponse:
        # Simple conversion for demo stability
        prompt = ""
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            prompt += f"{role.upper()}: {content}\n"
        
        # Add a hint for tool use
        if tools:
            prompt += "\nAVAILABLE TOOLS:\n"
            for t in tools:
                # Support both OpenAI and Anthropic-style schemas
                if "function" in t:
                    prompt += f"- {t['function']['name']}: {t['function']['description']}\n"
                else:
                    prompt += f"- {t['name']}: {t['description']}\n"

        # Run the generation in a thread to keep it async-friendly
        response = await asyncio.to_thread(self.model.generate_content, prompt)
        return LLMResponse(content=response.text, tool_calls=[])

    def get_default_model(self) -> str:
        return self.model_name
