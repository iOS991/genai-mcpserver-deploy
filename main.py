from fastmcp import FastMCP

mcp = FastMCP(name="IT Helpdesk MCP Server")

@mcp.tool
def classify_tickets(issue_description: str) -> dict:
    """
    Classify an IT support ticket based on issue description.
    """

    issue = issue_description.lower()

    if any(word in issue for word in ["vpn", "network", "wifi", "internet"]):
        category = "Network"
        team = "Infrastructure Team"
    elif any(word in issue for word in ["password", "login", "account", "authentication"]):
        category = "Authentication"
        team = "Security Team"
    elif any(word in issue for word in ["laptop", "desktop", "computer"]):
        category = "Hardware"
        team = "IT Support Team"
    elif any(word in issue for word in ["email", "outlook", "mail"]):
        category = "Email"
        team = "Messaging Team"
    else:
        category = "General Software"
        team = "Application Team"

    return {"category": category, "assigned_team": team}

@mcp.tool
def estimate_priority(issue_description: str) -> dict:
    """
    Estimate the priority of ticket based deterministic business rules.
    """

    issue = issue_description.lower()

    if any(word in issue for word in ["prodcution", "down", "critical", "outage"]):
        priority = "Critical"
        sla = "1 hour"
    elif any(word in issue for word in ["unable", "blocked", "failed"]):
        priority = "High"
        sla = "4 hours"
    elif any(word in issue for word in ["slow", "error", "issue"]):
        priority = "Medium"
        sla = "8 hours"
    else:
        priority = "Low"
        sla = "2 business days"
    return {"priority": priority, "sla": sla}

@mcp.tool
def generate_troubleshooting_steps(issue_description: str) -> list[str]:
    """
    Generate troubleshooting steps based on issue description.
    """

    issue = issue_description.lower()
    steps = []

    if "vpn" in issue:
        steps.append("Check VPN connection settings.")
        steps.append("Restart VPN client.")
        steps.append("Verify network connectivity.")
    elif "password" in issue:
        steps.append("Reset password using the self-service portal.")
        steps.append("Ensure Caps Lock is off when entering password.")
        steps.append("Contact IT support if issues persist.")
    elif "laptop" in issue or "desktop" in issue:
        steps.append("Restart the computer.")
        steps.append("Check for hardware issues (e.g., loose cables).")
        steps.append("Run diagnostics to identify hardware problems.")
    elif "email" in issue:
        steps.append("Check email server status.")
        steps.append("Verify email account settings.")
        steps.append("Clear email cache and cookies.")
    else:
        steps.append("Gather more information about the issue.")
        steps.append("Consult relevant documentation or knowledge base.")

    return steps

@mcp.tool
def estimate_resolution_time(priority: str) -> str:
    """
    Estimate resolution time based on priority.
    """

    priority = priority.lower()

    if priority == "critical":
        return "1 hour"
    elif priority == "high":
        return "4 hours"
    elif priority == "medium":
        return "8 hours"
    else:
        return "2 business days"

if __name__=="__main__":
    # mcp.run() # For local development, run the MCP server on http://localhost:8000
    mcp.run(transport="http", host="0.0.0.0", port=8080) # For production deployment, run the MCP server on http://<host>:8080


