"""
Entry point for running nexus as a module: python -m nexus
"""

from nexus.cli.commands import app

if __name__ == "__main__":
    app()
