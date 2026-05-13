"""
Demo 3 - Hooks. Watch the model think.

Hooks let you subscribe to events in the agent's lifecycle. Here we register
two callbacks - one before each tool call, one after - so you can see every
decision the model makes, live in the terminal.

Run it:
    python demo3.py                                                                                   # default query
    python demo3.py "What's 7 plus 6, and how many letters are in the word 'forty-two'?"             # uses add + count_letters
    python demo3.py "Is the word 'forty-two' longer than the number forty-two?"                      # uses count_letters, reasons about 42 on its own

Once you can see the loop, you can debug it.
"""

import sys

import httpx
from strands import Agent, tool
from strands.hooks import AfterToolCallEvent, BeforeToolCallEvent


@tool
def add(a: int, b: int) -> int:
    """Add two numbers together. Use this for any addition operation."""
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


def before_tool(event: BeforeToolCallEvent) -> None:
    print(f"\n🔧 Model chose: {event.tool_use['name']}")
    print(f"   With inputs: {event.tool_use['input']}", flush=True)


def after_tool(event: AfterToolCallEvent) -> None:
    result = event.result
    # Strands wraps tool results in a dict with a content list; unwrap for display.
    if isinstance(result, dict) and "content" in result:
        text = result["content"][0].get("text", result)
    else:
        text = result
    print(f"   ✅ Result: {text}\n", flush=True)


# callback_handler=None disables the default streaming output so the hook
# prints are easy to read on their own.
agent = Agent(tools=[add, count_letters, weather], callback_handler=None)
agent.add_hook(before_tool)
agent.add_hook(after_tool)


if __name__ == "__main__":
    default_query = "What's 7 plus 6, and how many letters are in the word 'forty-two'?"
    query = sys.argv[1] if len(sys.argv) > 1 else default_query
    result = agent(query)
    print(f"\n💬 {result}")
