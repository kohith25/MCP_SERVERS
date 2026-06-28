import sys
import logging
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s %(levelname)s %(message)s",
)

load_dotenv()

try:
    from .tools import execute_command
except ImportError:
    from tools import execute_command

mcp = FastMCP("TerminalServer")


@mcp.tool(
    name="execute_command",
    description="Execute a shell command inside the configured workspace."
)
def execute_command_tool(command: str) -> str:
    return execute_command(command)


if __name__ == "__main__":
    logging.info("Starting Terminal MCP Server")
    mcp.run()