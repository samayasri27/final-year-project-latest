"""Message bus module for decoupled channel-agent communication."""

from nexus.bus.events import InboundMessage, OutboundMessage
from nexus.bus.queue import MessageBus

__all__ = ["MessageBus", "InboundMessage", "OutboundMessage"]
