"""Chat channels module with plugin architecture."""

from nexus.channels.base import BaseChannel
from nexus.channels.manager import ChannelManager

__all__ = ["BaseChannel", "ChannelManager"]
