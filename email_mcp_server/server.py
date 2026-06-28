from mcp.server.fastmcp import FastMCP

from gmail_client import send_email

mcp = FastMCP("Email Server")


@mcp.tool()
def send_mail(
    to: str,
    subject: str,
    body: str
) -> str:
    """
    Send an email.
    """
    return send_email(to, subject, body)


if __name__ == "__main__":
    mcp.run()