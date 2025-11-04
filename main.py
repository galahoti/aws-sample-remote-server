from fastmcp import FastMCP

SERVER_NAME = "aws-mcp-server"
SERVER_VERSION = "0.1.0"

mcp = FastMCP(name=SERVER_NAME,host="0.0.0.0", stateless_http=True,port=8000)

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return their sum."""
    return a + b

@mcp.tool()
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers and return their product."""
    return a * b

@mcp.tool()
def greet_user(name: str) -> str:
    """Generate a friendly greeting message for the given user name."""
    cleaned = name.strip()
    if not cleaned:
        cleaned = "there"
    return f"Hello, {cleaned}! Welcome to {SERVER_NAME}."

@mcp.resource("resource://server-info")
def server_info() -> str:
    """Return server metadata including name, version, and available tools."""
    return f"{SERVER_NAME} v{SERVER_VERSION} - Tools: add_numbers, multiply_numbers, greet_user"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")