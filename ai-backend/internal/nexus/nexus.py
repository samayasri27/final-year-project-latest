"""High-level programmatic interface to nexus."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from nexus.agent.hook import AgentHook
from nexus.agent.loop import AgentLoop
from nexus.bus.queue import MessageBus
import logging

logger = logging.getLogger(__name__)


@dataclass(slots=True)
class RunResult:
    """Result of a single agent run."""

    content: str
    tools_used: list[str]
    messages: list[dict[str, Any]]


class Nexus:
    """Programmatic facade for running the nexus agent.

    Usage::

        bot = Nexus.from_config()
        result = await bot.run("Summarize this repo", hooks=[MyHook()])
        print(result.content)
    """

    def __init__(self, loop: AgentLoop) -> None:
        self._loop = loop

    @classmethod
    def from_config(
        cls,
        config_path: str | Path | None = None,
        *,
        workspace: str | Path | None = None,
    ) -> Nexus:
        """Create a Nexus instance from a config file.

        Args:
            config_path: Path to ``config.json``.  Defaults to
                ``~/.nexus/config.json``.
            workspace: Override the workspace directory from config.
        """
        from nexus.config.loader import load_config, resolve_config_env_vars
        from nexus.config.schema import Config

        resolved: Path | None = None
        if config_path is not None:
            resolved = Path(config_path).expanduser().resolve()
            if not resolved.exists():
                raise FileNotFoundError(f"Config not found: {resolved}")

        from dotenv import load_dotenv
        load_dotenv()

        config: Config = resolve_config_env_vars(load_config(resolved))
        if workspace is not None:
            config.agents.defaults.workspace = str(
                Path(workspace).expanduser().resolve()
            )
        
        defaults = config.agents.defaults
        model = os.environ.get("MODEL_NAME") or defaults.model

        provider = _make_provider(config, model=model)
        bus = MessageBus()
        defaults = config.agents.defaults

        loop = AgentLoop(
            bus=bus,
            provider=provider,
            workspace=Path(config.agents.defaults.workspace),
            model=model,
            max_iterations=defaults.max_tool_iterations,
            context_window_tokens=defaults.context_window_tokens,
            context_block_limit=defaults.context_block_limit,
            max_tool_result_chars=defaults.max_tool_result_chars,
            provider_retry_mode=defaults.provider_retry_mode,
            web_config=config.tools.web,
            exec_config=config.tools.exec,
            restrict_to_workspace=config.tools.restrict_to_workspace,
            mcp_servers=config.tools.mcp_servers,
            timezone=defaults.timezone,
            unified_session=defaults.unified_session,
        )
        return cls(loop)

    async def run(
        self,
        message: str,
        *,
        session_key: str = "sdk:default",
        hooks: list[AgentHook] | None = None,
    ) -> RunResult:
        """Run the agent once and return the result.

        Args:
            message: The user message to process.
            session_key: Session identifier for conversation isolation.
                Different keys get independent history.
            hooks: Optional lifecycle hooks for this run.
        """
        prev = self._loop._extra_hooks
        if hooks is not None:
            self._loop._extra_hooks = list(hooks)
        try:
            response = await self._loop.process_direct(
                message, session_key=session_key,
            )
        finally:
            self._loop._extra_hooks = prev

        content = (response.content if response else None) or ""
        return RunResult(content=content, tools_used=[], messages=[])


def _make_provider(config: Any, model: str | None = None) -> Any:
    """Create the LLM provider from config (extracted from CLI)."""
    from nexus.providers.base import GenerationSettings
    from nexus.providers.registry import find_by_name
    from nexus.providers.groq_manager import GroqKeyManager

    model = model or config.agents.defaults.model
    provider_name = config.get_provider_name(model) if hasattr(config, "get_provider_name") else None
    
    # Auto-detect Groq for any model if we have Groq keys
    is_groq_model = False 
    if not provider_name and is_groq_model:
        provider_name = "groq"
        
    p = config.get_provider(model) if hasattr(config, "get_provider") else None
    spec = find_by_name(provider_name) if provider_name else None
    backend = spec.backend if spec else "openai_compat"

    # GROQ LOAD BALANCER INTEGRATION
    api_key = p.api_key if p else None
    api_base = config.get_api_base(model) if hasattr(config, "get_api_base") else None
    
    if provider_name == "groq" or is_groq_model or (api_base and "groq" in api_base.lower()):
        manager = GroqKeyManager()
        api_key = manager.get_random_key()
        api_base = api_base or "https://api.groq.com/openai/v1"
        provider_name = "groq" # Ensure it's set

    if backend == "azure_openai":
        if not api_key or not api_base:
            raise ValueError("Azure OpenAI requires api_key and api_base in config.")
    elif backend == "openai_compat" and not (model and model.startswith("bedrock/")):
        needs_key = not api_key or api_key == "no-key"
        exempt = spec and (spec.is_oauth or spec.is_local or spec.is_direct)
        if needs_key and not exempt:
            raise ValueError(f"No API key configured for provider '{provider_name}'. Please check your .env for GROQ_API_KEY_1.")

    if backend == "openai_codex":
        from nexus.providers.openai_codex_provider import OpenAICodexProvider

        provider = OpenAICodexProvider(default_model=model)
    elif backend == "github_copilot":
        from nexus.providers.github_copilot_provider import GitHubCopilotProvider

        provider = GitHubCopilotProvider(default_model=model)
    elif backend == "azure_openai":
        from nexus.providers.azure_openai_provider import AzureOpenAIProvider

        provider = AzureOpenAIProvider(
            api_key=api_key, api_base=api_base, default_model=model
        )
    elif backend == "anthropic":
        from nexus.providers.anthropic_provider import AnthropicProvider

        provider = AnthropicProvider(
            api_key=api_key,
            api_base=api_base,
            default_model=model,
            extra_headers=p.extra_headers if p else None,
        )
    else:
        # The provider name is the key in the providers dict, or use the default from agents.defaults
        p_name = config.agents.defaults.provider
        if p_name == "gemini":
            from nexus.providers.gemini_provider import GeminiProvider
            return GeminiProvider(api_key=api_key, model=model)
        
        from nexus.providers.openai_compat_provider import OpenAICompatProvider

        # Use Groq rotation if applicable
        if spec and spec.name == "groq":
            from nexus.providers.groq_manager import GroqKeyManager
            from nexus.config.loader import get_config_path
            manager = GroqKeyManager(config_path=get_config_path())
            rotated_key = manager.get_random_key()
            logger.info("Using rotated Groq API key in core")
            
            provider = OpenAICompatProvider(
                api_key=rotated_key,
                api_base=api_base,
                default_model=model,
                extra_headers=p.extra_headers if p else None,
                spec=spec,
                groq_manager=manager,
            )
        else:
            provider = OpenAICompatProvider(
                api_key=api_key,
                api_base=api_base,
                default_model=model,
                extra_headers=p.extra_headers if p else None,
                spec=spec,
            )

    defaults = config.agents.defaults
    provider.generation = GenerationSettings(
        temperature=defaults.temperature,
        max_tokens=defaults.max_tokens,
        reasoning_effort=defaults.reasoning_effort,
    )
    return provider
