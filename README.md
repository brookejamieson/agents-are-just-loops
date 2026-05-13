# Agents Are Just Loops

Companion code for the YouTube video **Agents Are Just Loops** by [Brooke Jamieson](https://www.linkedin.com/in/brookejamieson/) (link TBD - coming once the video is published).

> This sample works with [Amazon Bedrock](https://aws.amazon.com/bedrock/?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el) (default) and any other [Strands-supported model provider](https://strandsagents.com/docs/user-guide/concepts/model-providers/) - including Ollama for local, free use.

> Two lines of setup, one function, one call. That's a working AI agent.

```python
from strands import Agent, tool

@tool
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

agent = Agent(tools=[add])
agent("What is 42 plus 58?")
```

That's `demo1.py`. Four demos, each a little more capable than the last, all running on the same mechanism: a loop. The model receives input, decides if it needs a tool, runs the tool, looks at the result, and decides what to do next.

Built with the [Strands Agents SDK](https://strandsagents.com) - open source, from AWS, model-driven.

## What's in here

| File | What it shows | In the video |
|------|---------------|--------------|
| [`demo1.py`](demo1.py) | A single tool. One function, one decorator, one agent. | Demo 1 |
| [`demo2.py`](demo2.py) | Three tools on one agent. The model picks the right one and chains them when a question needs more than one. | Demo 2 |
| [`demo3.py`](demo3.py) | Hooks. Watch every decision the model makes, live in the terminal. | Demo 3 |
| [`demo4.py`](demo4.py) | An orchestrator that routes to specialist agents. Same loop, just nested. | Demo 4 |
| [`run_all.sh`](run_all.sh) | Runs every query from the video in one go. | - |

## Setup

You'll need Python 3.10 or newer. On macOS you may need to use `python3` and `pip3` if `python` points to Python 2.

```bash
# Clone and cd in
git clone <this-repo-url>
cd agents-are-just-loops

# Create a virtual environment
python -m venv .venv

# Activate it
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate.bat     # Windows (CMD)
# .venv\Scripts\Activate.ps1     # Windows (PowerShell)

# Install dependencies
pip install -r requirements.txt
```

## Pick a model

Strands defaults to **Amazon Bedrock** with Claude Sonnet 4. That's what I use in the video.

**Not sure? Start with Ollama.** It runs models locally, it's free, no account needed, works on any laptop with enough RAM. Jump to [Option B](#option-b-ollama-local-free-no-account).

Either way, the code in the demos stays the same.

### Option A: Amazon Bedrock (default - what's in the video)

> 💡 **Use a dev or sandbox AWS account if you can.** These demos don't create, delete, or modify any AWS resources - they only call the Bedrock model API - but it's good practice to keep experimentation out of production accounts. If you only have one account, scope an IAM role to just the model invocation actions (`bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`, and `bedrock:GetInferenceProfile` for the cross-region profile) rather than admin credentials - see the [Bedrock inference prerequisites](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-prereq.html?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el). Bedrock calls cost a small amount per request - [pricing here](https://aws.amazon.com/bedrock/pricing/?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el).

1. Configure AWS credentials with [`aws configure`](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el) or the [Boto3 credentials docs](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/credentials.html).
2. Pick a region that supports the Claude Sonnet 4 cross-region inference profile - `us-east-1`, `us-east-2`, or `us-west-2` are all good bets.
3. Enable model access for Claude Sonnet 4 in the [Bedrock console](https://console.aws.amazon.com/bedrock/home?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el#/modelaccess) - [AWS walkthrough](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access-modify.html?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el).
4. Run any demo. Nothing to change in the code.

```bash
python demo1.py
```

### Option B: Ollama (local, free, no account)

1. Install [Ollama](https://ollama.com) for your OS.
2. Pull a model that supports tool use - [here's the list](https://ollama.com/search?c=tools). `llama3.1` works well:
   ```bash
   ollama pull llama3.1
   ```
3. In each demo file, swap the default model for an Ollama one. Two lines change in `demo1.py`, `demo2.py`, and `demo3.py`:

   ```python
   from strands.models.ollama import OllamaModel

   ollama_model = OllamaModel(host="http://localhost:11434", model_id="llama3.1")
   agent = Agent(model=ollama_model, tools=[add])   # <-- pass model= to Agent(...)
   ```

   For `demo4.py`, pass the same `ollama_model` to **every** `Agent(...)` call - the orchestrator, `math_tutor`'s inner agent, and `writing_helper`'s inner agent. Each nested agent needs its own model.

More detail in the [Strands Ollama docs](https://strandsagents.com/docs/user-guide/concepts/model-providers/ollama/).

### Option C: any other provider

Strands works with OpenAI, Anthropic, LiteLLM, Mistral, and more. Same pattern as Ollama - import the model class, construct it, pass it to `Agent(...)`. See the [model providers docs](https://strandsagents.com/docs/user-guide/concepts/model-providers/).

## Run the demos

### Demo 1 - A single tool

```bash
python demo1.py
```

The agent takes the question `"What is 42 plus 58?"`, decides it needs the `add` tool, calls the Python function, and responds. You'll see the model's response stream to your terminal, ending with the number 100.

To see the tool get called, uncomment the `print(">>> Tool was called!")` line inside `add` and run it again. You'll see the print fire before the response comes back - that's the loop.

### Demo 2 - Multiple tools

```bash
python demo2.py "How many letters are in 'celebration'?"
python demo2.py "What's the weather in Miami, Florida?"
python demo2.py "What's 7 plus 6, and how many letters are in the word 'forty-two'?"
```

Same agent, three tools. The model reads the docstrings and picks. Give it a question that needs more than one and it chains them.

The `weather` tool hits the [National Weather Service API](https://www.weather.gov/documentation/services-web-api) - free, no key needed, US locations only.

### Demo 3 - Hooks

```bash
python demo3.py "What's 7 plus 6, and how many letters are in the word 'forty-two'?"
python demo3.py "Is the word 'forty-two' longer than the number forty-two?"
```

Before and after each tool call, a hook prints what the model chose and what came back. Nothing is hidden. On that second query, watch it call `count_letters` but skip `add` - it reasons about the number on its own.

### Demo 4 - Orchestrator

```bash
python demo4.py "Can you help me solve 15% of 240?"
python demo4.py "How do I fix this sentence: 'The meeting was attended by me and her went to lunch after'"
```

Two specialist agents (`math_tutor`, `writing_helper`) wrapped as tools. An orchestrator routes. The orchestrator doesn't know math or grammar - it knows which agent does.

Nested agents make multiple model calls, so each query takes a bit longer - 15-20 seconds is normal.

### Run everything at once

```bash
bash run_all.sh
```

On Windows, run this in Git Bash or WSL, or just run each demo individually.

## Did it work?

If `python demo1.py` ended with the agent saying something like `The answer is 100`, you're set up correctly and every other demo will work.

## Troubleshooting

<details>
<summary><b><code>ModuleNotFoundError: No module named 'strands'</code></b></summary>

Your virtual environment isn't activated, or the install didn't run. Activate the venv (`source .venv/bin/activate`) and run `pip install -r requirements.txt` again.
</details>

<details>
<summary><b>Bedrock error: <code>AccessDeniedException</code> or "You don't have access to the model"</b></summary>

You need to enable model access in Bedrock:
1. Go to the [Bedrock console](https://console.aws.amazon.com/bedrock/home?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el#/modelaccess) in a supported region (`us-east-1`, `us-east-2`, or `us-west-2`).
2. Click "Modify model access" and enable Anthropic Claude Sonnet 4.
3. Wait a minute for it to activate, then run the demo again.

If you're on the wrong region, either switch your AWS profile's default region or set `AWS_REGION=us-west-2` before running.
</details>

<details>
<summary><b>Bedrock error: <code>Unable to locate credentials</code></b></summary>

Run `aws configure` to set up your credentials, or export `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` in your shell. [AWS docs](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html?trk=0fc6058e-ef5a-4fc9-bc07-6efe2c3c9de4&sc_channel=el).
</details>

<details>
<summary><b>Ollama error: <code>Connection refused</code> or similar</b></summary>

Ollama isn't running. Start it by running `ollama serve` in a separate terminal, or launch the Ollama app. Then run the demo again.
</details>

<details>
<summary><b>Ollama: the model picks the wrong tool, or doesn't use tools at all</b></summary>

Smaller local models are less reliable at tool use than frontier models. If you're getting weird behavior, try a bigger model like `llama3.3`, or run against Bedrock or OpenAI to see the difference. This is also a real lesson - model choice affects agent behavior.
</details>

<details>
<summary><b>Weather tool fails for a non-US location</b></summary>

The National Weather Service API is US-only. Swap the tool for your country's equivalent, or just use a US city in your test query.
</details>

<details>
<summary><b>The agent picks the wrong tool for my question</b></summary>

This is usually a docstring problem - the model has no basis for choosing between two tools with similar descriptions. Tighten the docstrings so each tool's purpose is unambiguous. This is the Demo 2 teaching moment from the video: docstrings are your API contract with the model.
</details>

## Break things

Clone it, run the demos, change things, see what happens. A few ideas to get going:

- **Swap a docstring for a vague one** and see the model start to fumble. Change `"""Add two numbers together."""` to `"""A helpful tool."""` and watch what breaks.
- **Add your own tool.** Copy the pattern - a decorated function with a clear docstring - and give the agent a new capability. A dictionary lookup, a joke generator, whatever.
- **Swap the model provider.** Run the same demos against Ollama and Bedrock and compare the tool-selection behavior. This is where you start to feel the "model is the architecture" idea.
- **Break the hooks.** In `demo3.py`, change what gets printed, or filter by tool name, or count how many times each tool gets called per run.
- **Nest deeper.** In `demo4.py`, give the `math_tutor` agent access to `writing_helper` as a tool. See what happens when a math question has a writing sub-question inside it.

## Next steps

- [**Deploy Production-Ready Agents in 22 Minutes with AgentCore Runtime**](https://www.youtube.com/watch?v=Q-tYIAuv9WI) - [Morgan's](https://www.linkedin.com/in/morganwilliscloud) walkthrough on taking an agent like this to production.
- [**We Need to Talk About AI Agent Architectures**](https://www.youtube.com/watch?v=jI4AYvvA7ck) - [Morgan](https://www.linkedin.com/in/morganwilliscloud) on production agent architectures.
- [**Strands Agents docs**](https://strandsagents.com) - model providers, hooks, multi-agent patterns, deployment.
- [**Strands Agents SDK on GitHub**](https://github.com/strands-agents/sdk-python) - the source.

## License

MIT-0 - see [LICENSE](LICENSE).
