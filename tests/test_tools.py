from app.tools import (
    get_asset,
    get_ticket,
    list_support_teams
)


def test_asset():
    assert get_asset("AST-1002")["employee"] == "Arjun Mehta"


def test_ticket():
    assert get_ticket("INC-2041")["priority"] == "High"


def test_teams():
    assert "Endpoint Support" in list_support_teams()