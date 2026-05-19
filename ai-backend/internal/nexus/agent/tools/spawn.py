"""Spawn tool for creating background subagents."""

from typing import TYPE_CHECKING, Any

from nexus.agent.tools.base import Tool, tool_parameters
from nexus.agent.tools.schema import StringSchema, tool_parameters_schema

if TYPE_CHECKING:
    from nexus.agent.subagent import SubagentManager


@tool_parameters(
    tool_parameters_schema(
        task=StringSchema("The task for the subagent to complete"),
        label=StringSchema("Optional short label for the task (for display)"),
        role=StringSchema("Specialized role for the agent (e.g., product_manager, frontend_engineer, backend_engineer)"),
        required=["task"],
    )
)
class SpawnTool(Tool):
    """Tool to spawn a subagent for background task execution."""

    def __init__(self, manager: "SubagentManager"):
        self._manager = manager
        self._origin_channel = "cli"
        self._origin_chat_id = "direct"
        self._session_key = "cli:direct"

    def set_context(self, channel: str, chat_id: str) -> None:
        """Set the origin context for subagent announcements."""
        self._origin_channel = channel
        self._origin_chat_id = chat_id
        self._session_key = f"{channel}:{chat_id}"

    @property
    def name(self) -> str:
        return "spawn"

    @property
    def description(self) -> str:
        return (
            "Spawn a subagent to handle a task in the background. "
            "Use this for complex or time-consuming tasks that can run independently. "
            "Specifying a 'role' allows you to delegate to a specialized department expert. "
            "The subagent will complete the task and report back when done."
        )

    async def execute(self, task: str, label: str | None = None, role: str | None = None, **kwargs: Any) -> str:
        """Spawn a subagent to execute the given task."""
        return await self._manager.spawn(
            task=task,
            label=label,
            role=role,
            origin_channel=self._origin_channel,
            origin_chat_id=self._origin_chat_id,
            session_key=self._session_key,
        )
