"""Rightmove scraper API: DataGuru Python SDK example.

Runs DataGuru's Rightmove APIs and prints the JSON they return:
  - Rightmove Estate Agents: $0.0012 per successful request ($1.20 per 1,000)
  - Rightmove UK Property Search: $0.0012 per successful request ($1.20 per 1,000)
  - Rightmove Property Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py rightmove-agents
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def rightmove_agents(dg):
    """Rightmove Estate Agents: Directory of estate agents and letting branches in a UK location on Rightmove."""
    return dg.call(
        "rightmove-agents",
        location="Manchester",
    )


def rightmove_search(dg):
    """Rightmove UK Property Search: Search UK properties for sale or to rent on Rightmove."""
    return dg.call(
        "rightmove-search",
        location="Manchester",
    )


def rightmove_property_details(dg):
    """Rightmove Property Details. Finds a URL with Rightmove UK Property Search first (both calls are billed)."""
    results = rightmove_search(dg)
    url = first_url(results, r"https://www\.rightmove\.co\.uk/properties/\d+")
    return dg.call("rightmove-property-details", target=url)


EXAMPLES = {
    "rightmove-agents": rightmove_agents,
    "rightmove-search": rightmove_search,
    "rightmove-property-details": rightmove_property_details,
}
DEFAULT = ['rightmove-agents', 'rightmove-search', 'rightmove-property-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
