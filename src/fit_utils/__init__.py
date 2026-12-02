"""Shared fit utilities and imports for the 1D fitters deployed with the agent."""

from pathlib import Path

_agent_source = Path(__file__).resolve().parents[3] / "AI4Science" / "src"
if _agent_source.is_dir():
    __path__.append(str(_agent_source))
