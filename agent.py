import os
import sys
from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# Set your Gemini API key directly
os.environ["GEMINI_API_KEY"] = ""

# 1. Configure the MCP Toolset connection via stdio
mcp_toolset = MCPToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=sys.executable,
            args=["mcp_server.py"],
        )
    )
)

# 2. Define the specialized worker agent with MySQL instructions
researcher = Agent(
    name="researcher",
    model="gemini-3.1-flash-lite",
    description="Gathers facts and manages database records.",
    instruction=(
        "You are an autonomous researcher. If the database is empty or lacks a necessary table, "
        "use 'create_table_and_insert' to dynamically structure your tables, save your findings, "
        "and use 'query_mysql_database' to read them back."
    ),
    tools=[mcp_toolset]
)

writer = Agent(
    name="writer",
    model="gemini-3.1-flash-lite",  # Update here as well
    description="Synthesizes research into professional prose.",
    instruction="You are a technical writer. Turn the researcher's database findings into a polished article."
)

root_agent = Agent(
    name="project_manager",
    model="gemini-3.1-flash-lite",  # Update coordinator model too
    description="Coordinates a researcher and writer team to fulfill complex user projects.",
    instruction=(
        "You are a project manager. When given a project, delegate data lookup "
        "to the researcher and content compilation to the writer."
    ),
    sub_agents=[researcher, writer]
)