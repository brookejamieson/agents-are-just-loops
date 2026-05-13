"""
Demo 1 - A single tool.

One function, one decorator, one agent. That's a working AI agent.

The model takes the question, decides it needs the `add` tool, calls it, and
writes a response using the result.

Run it:
    python demo1.py

To see the model actually call the tool, uncomment the print line below and
run it again. You'll see ">>> Tool was called!" print before the response -
that's the loop.
"""

from strands import Agent, tool


@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    # Uncomment this line to see the tool get called:
    # print(">>> Tool was called!")
    return a + b


agent = Agent(tools=[add])
agent("What is 42 plus 58?")
