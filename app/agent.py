from app.tools import (
    get_asset,
    get_ticket,
    list_support_teams
)

from app.knowledge import (
    search_it_guide
)


def run_agent(message):

    text = message.upper()

    if "AST-" in text:

        for word in text.split():

            if word.startswith("AST-"):
                return get_asset(word)

    if "INC-" in text:

        for word in text.split():

            if word.startswith("INC-"):
                return get_ticket(word)

    if "TEAM" in text:
        return list_support_teams()

    if "POLICY" in text:
        return search_it_guide(message)

    return {
        "response":
        "I could not understand the request."
    }