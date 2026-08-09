# ProjectResearchServer

A multi-agent orchestrator framework built with the Google Agent Development Kit (ADK) that automates research tasks and technical writing by integrating with relational databases.

## Overview
This project leverages a hierarchical agent architecture to manage the full lifecycle of a research project:
1. **Project Manager**: Coordinates the workflow between specialized sub-agents.
2. **Researcher**: Autonomous agent responsible for data discovery and database persistence.
3. **Writer**: Professional technical writer that synthesizes research findings into final prose.

The system utilizes Model Context Protocol (MCP) to interact with a MySQL database via a dedicated MCP server.

## Architecture
*   **Framework**: [Google Agent Development Kit (ADK)](https://github.com/google/agent-development-kit)
*   **Database Integration**: MCP Toolset for secure database operations (`create_table_and_insert`, `query_mysql_database`).
*   **Models**: Gemini 3.1 Flash Lite.

## Setup & Configuration

### Prerequisites
*   Python 3.10+
*   MySQL Server
*   Gemini API Key

### Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/danialkh/ProjectResearchServer.git](https://github.com/danialkh/ProjectResearchServer.git)
   cd ProjectResearchServer

```

2. Set your environment variables:
Create a `.env` file in the root directory:
```text
GEMINI_API_KEY=your_gemini_api_key_here
MYSQL_HOST=your_host
MYSQL_USER=your_user
MYSQL_PASSWORD=your_password
MYSQL_DB=your_database

```


3. Ensure dependencies are installed (refer to `requirements.txt`).

## Usage

Run the main orchestrator script:

```bash
python agent.py

```

```bash
adk web .

```


```bash
mcp dev mcp_server.py

```




## Security Note

This project uses environment variables to manage sensitive API keys and database credentials. **Never commit `.env` files or hardcode credentials directly into your source code.**
"""

with open("README.md", "w") as f:
f.write(readme_content)

```

This file outlines the architecture, setup instructions, and includes a security reminder regarding the use of environment variables, which will help you maintain compliance with repository safety standards moving forward.

```
