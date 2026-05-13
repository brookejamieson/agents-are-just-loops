"""
Demo 2 - Multiple tools.

Same agent, three tools. The model reads the docstrings and picks the right
one for the question. If a question needs more than one tool, it chains them
together - no routing logic on our side.

Run it:
    python demo2.py                                                          # default query
    python demo2.py "How many letters are in 'celebration'?"                 # count_letters
    python demo2.py "What's the weather in Miami, Florida?"                  # weather
    python demo2.py "What's 7 plus 6, and how many letters are in the word 'forty-two'?"   # chains add + count_letters

The `weather` tool uses the National Weather Service API - free, no key
needed, US locations only.
"""

import sys

import httpx
from strands import Agent, tool


@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


@tool
def count_letters(word: str) -> int:
    """Count the number of letters in a word."""
    return len(word)


@tool
def weather(latitude: float, longitude: float) -> str:
    """Get the current weather forecast for a location using lat/long coordinates."""
    url = f"https://api.weather.gov/points/{latitude},{longitude}"
    response = httpx.get(url, headers={"User-Agent": "demo"})
    forecast_url = response.json()["properties"]["forecast"]
    forecast = httpx.get(forecast_url, headers={"User-Agent": "demo"})
    return forecast.json()["properties"]["periods"][0]["detailedForecast"]


agent = Agent(tools=[add, count_letters, weather])


if __name__ == "__main__":
    default_query = "How many letters are in the word 'celebration'?"
    query = sys.argv[1] if len(sys.argv) > 1 else default_query
    agent(query)
