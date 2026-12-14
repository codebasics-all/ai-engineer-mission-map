"""Expose the company tools over MCP so any agent (Claude, ChatGPT, your LangGraph agent) can use them.
Run: python src/mcp_server.py
"""
from mcp.server.fastmcp import FastMCP
import tools

mcp = FastMCP("codebasics-agent-ops")

@mcp.tool()
def get_record(txn_id: str) -> dict:
    """Look up one record by its id."""
    return tools.get_record(txn_id)

# TODO: add get_policy, issue_refund and escalate as tools.
# Write a clear docstring for each: the model reads it to decide when to call the tool.
# Think: should issue_refund ever be callable without a human check? Where does that guard live?

if __name__ == "__main__":
    mcp.run()
