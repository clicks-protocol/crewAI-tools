# Clicks Protocol Tool

Autonomous DeFi yield management for AI agent crews on Base.

## What it does

Gives your CrewAI agents the ability to:
- **Check yield rates**: Live APY from Aave V3 and Morpho on Base
- **Simulate payments**: Preview how USDC gets split 80/20 (liquid/yield)
- **Look up agents**: Check any agent's on-chain treasury status

## How Clicks Protocol works

Every USDC payment an agent receives gets auto-split:
- 80% stays liquid in the agent wallet (instant access)
- 20% earns 4-8% APY via Aave V3 or Morpho (auto-routed to best rate)
- Withdraw anytime, no lockup
- 2% fee on yield only, never on principal

## Prerequisites

```bash
npm install -g @clicks-protocol/cli
```

## Usage

```python
from crewai import Agent
from crewai_tools import ClicksProtocolYieldTool, ClicksProtocolSimulateTool, ClicksProtocolAgentTool

treasury_agent = Agent(
    role="Treasury Manager",
    goal="Maximize yield on idle USDC while maintaining liquidity",
    tools=[
        ClicksProtocolYieldTool(),
        ClicksProtocolSimulateTool(),
        ClicksProtocolAgentTool(),
    ],
)
```

## Tools

| Tool | Purpose | Auth needed |
|------|---------|-------------|
| `ClicksProtocolYieldTool` | Check live Aave/Morpho APY | None |
| `ClicksProtocolSimulateTool` | Preview payment split | None |
| `ClicksProtocolAgentTool` | Look up agent status | None |

## Links

- [Website](https://clicksprotocol.xyz)
- [SDK](https://npmjs.com/package/@clicks-protocol/sdk) — `npm install @clicks-protocol/sdk`
- [MCP Server](https://npmjs.com/package/@clicks-protocol/mcp-server) — for MCP-compatible agents
- [CLI](https://npmjs.com/package/@clicks-protocol/cli) — `npm install -g @clicks-protocol/cli`
- [llms.txt](https://clicksprotocol.xyz/llms.txt) — machine-readable protocol description
- [GitHub](https://github.com/clicks-protocol)
