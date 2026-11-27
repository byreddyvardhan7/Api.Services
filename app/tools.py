from uuid import uuid4

ASSETS = {
    "AST-1001": {
        "device": "Dell Latitude 5440",
        "employee": "Nisha Rao",
        "department": "Finance",
        "status": "In Service"
    },
    "AST-1002": {
        "device": "HP EliteBook 840",
        "employee": "Arjun Mehta",
        "department": "Engineering",
        "status": "In Service"
    }
}

TICKETS = {
    "INC-2041": {
        "category": "Laptop Display",
        "priority": "High",
        "status": "In Progress",
        "team": "Endpoint Support"
    }
}

TEAMS = {
    "Endpoint Support":
        "Handles laptops and desktops",

    "Network Support":
        "Handles VPN and connectivity",

    "Identity Support":
        "Handles passwords and accounts"
}


def get_asset(asset_tag):
    return ASSETS.get(
        asset_tag,
        {"error": "Asset not found"}
    )


def get_ticket(ticket_id):
    return TICKETS.get(
        ticket_id,
        {"error": "Ticket not found"}
    )


def list_support_teams():
    return TEAMS


def prepare_incident_draft(
    asset_tag,
    issue_description,
    priority
):
    return {
        "draft_id": str(uuid4())[:8],
        "asset": asset_tag,
        "issue": issue_description,
        "priority": priority
    }