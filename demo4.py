"""
Demo 4 - Orchestrator. Agents using other agents.

Two specialist agents (math_tutor, writing_helper) wrapped as @tool functions.
An orchestrator agent decides which specialist to call. Same loop - just
nested. The orchestrator's loop calls a tool, that tool happens to be another
agent, and that agent runs its own loop.

Run it:
    python demo4.py                                                                                                    # default query (math)
    python demo4.py "Can you help me solve 15% of 240?"                                                                # routes to math_tutor
    python demo4.py "How do I fix this sentence: 'The meeting was attended by me and her went to lunch after'"         # routes to writing_helper

Nested agents mean multiple model calls - each query takes 15-20 seconds.
That's normal.
"""

import sys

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
def math_tutor(question: str) -> str:
    """Answer math questions. Use for anything involving numbers, equations, or calculations."""
    math_agent = Agent(
        system_prompt="You are a patient math tutor. Show your work step by step.",
        tools=[add],
    )
    return str(math_agent(question))


@tool
def writing_helper(question: str) -> str:
    """Help with writing, grammar, and language questions."""
    writing_agent = Agent(
        system_prompt="You are a friendly writing coach. Keep explanations simple."
    )
    return str(writing_agent(question))


orchestrator = Agent(
    system_prompt="You are a helpful teaching assistant. Route questions to the right specialist.",
    tools=[math_tutor, writing_helper, count_letters],
)


if __name__ == "__main__":
    default_query = "Can you help me solve 15% of 240?"
    query = sys.argv[1] if len(sys.argv) > 1 else default_query
    orchestrator(query)
