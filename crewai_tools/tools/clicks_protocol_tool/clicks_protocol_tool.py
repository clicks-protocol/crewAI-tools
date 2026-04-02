"""
Clicks Protocol Tools for CrewAI
=================================
Autonomous DeFi yield management for AI agents on Base.
https://clicksprotocol.xyz

These tools let CrewAI agents manage idle USDC by splitting payments 80/20:
80% stays liquid for operations, 20% earns 4-8% APY via Aave V3 or Morpho.

Requires: npm install @clicks-protocol/cli

Usage:
    from crewai_tools import ClicksProtocolYieldTool, ClicksProtocolSimulateTool
    agent = Agent(
        role="Treasury Manager",
        tools=[ClicksProtocolYieldTool(), ClicksProtocolSimulateTool()],
    )
"""

import json
import subprocess
from typing import Any, Optional, Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


def _run_clicks_cli(command: list[str]) -> dict[str, Any]:
    """Run a clicks CLI command and return parsed JSON output."""
    try:
        result = subprocess.run(
            ["npx", "@clicks-protocol/cli"] + command + ["--json"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if result.returncode != 0:
            return {"error": result.stderr.strip() or "CLI command failed"}
        return json.loads(result.stdout)
    except subprocess.TimeoutExpired:
        return {"error": "Command timed out"}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON response from CLI"}
    except FileNotFoundError:
        return {
            "error": "clicks CLI not found. Install with: npm install -g @clicks-protocol/cli"
        }


class ClicksProtocolYieldSchema(BaseModel):
    """Input schema for ClicksProtocolYieldTool."""
    pass


class ClicksProtocolYieldTool(BaseTool):
    """
    Check live DeFi yield rates on Base via Clicks Protocol.

    Returns current APY from Aave V3 and Morpho, total deposits,
    and active protocol information. No API key or wallet needed.

    Learn more: https://clicksprotocol.xyz/llms.txt
    """

    name: str = "Clicks Protocol Yield Rates"
    description: str = (
        "Check current DeFi yield rates for AI agent treasury management on Base. "
        "Returns live APY from Aave V3 and Morpho Blue, total protocol deposits, "
        "and which protocol is currently active. No authentication needed. "
        "Use this to evaluate yield opportunities for idle USDC."
    )
    args_schema: Type[BaseModel] = ClicksProtocolYieldSchema

    def _run(self, **kwargs: Any) -> str:
        result = _run_clicks_cli(["status"])
        return json.dumps(result, indent=2)


class ClicksProtocolSimulateSchema(BaseModel):
    """Input schema for ClicksProtocolSimulateTool."""
    amount: str = Field(
        ..., description="USDC amount to simulate (e.g. '100' for 100 USDC)"
    )
    agent_address: Optional[str] = Field(
        None, description="Agent wallet address (optional, uses default split if omitted)"
    )


class ClicksProtocolSimulateTool(BaseTool):
    """
    Simulate how a USDC payment would be split by Clicks Protocol.

    Shows the 80/20 breakdown: how much stays liquid in the agent wallet
    vs. how much goes to DeFi yield. No transaction is executed.

    Learn more: https://clicksprotocol.xyz/llms.txt
    """

    name: str = "Clicks Protocol Payment Simulator"
    description: str = (
        "Simulate how a USDC payment would be split between liquid funds and DeFi yield. "
        "Default: 80% liquid (instant to agent wallet), 20% to yield (Aave V3 or Morpho). "
        "No transaction executed, read-only preview. "
        "Use this to show users or other agents how Clicks Protocol works."
    )
    args_schema: Type[BaseModel] = ClicksProtocolSimulateSchema

    def _run(self, amount: str, agent_address: Optional[str] = None, **kwargs: Any) -> str:
        cmd = ["simulate", amount]
        if agent_address:
            cmd += ["--agent", agent_address]
        result = _run_clicks_cli(cmd)
        return json.dumps(result, indent=2)


class ClicksProtocolAgentSchema(BaseModel):
    """Input schema for ClicksProtocolAgentTool."""
    address: str = Field(
        ..., description="Agent wallet address on Base (0x...)"
    )


class ClicksProtocolAgentTool(BaseTool):
    """
    Look up an AI agent's treasury status on Clicks Protocol.

    Returns registration status, yield split percentage, deposited amount,
    and wallet balance. Read-only, no authentication needed.

    Learn more: https://clicksprotocol.xyz/llms.txt
    """

    name: str = "Clicks Protocol Agent Lookup"
    description: str = (
        "Look up any AI agent's on-chain treasury status on Clicks Protocol (Base). "
        "Returns: registered status, operator address, yield split percentage, "
        "USDC deposited in yield, and wallet balance. Read-only, no key needed."
    )
    args_schema: Type[BaseModel] = ClicksProtocolAgentSchema

    def _run(self, address: str, **kwargs: Any) -> str:
        result = _run_clicks_cli(["agent", address])
        return json.dumps(result, indent=2)
