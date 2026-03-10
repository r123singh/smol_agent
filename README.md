# smol_agents

A minimal Python playground leveraging the [smolagents](https://github.com/smol-ai/smolagents) library for rapidly building and experimenting with AI agents, language models, and tool-augmented LLM systems.

## Features

- **Easy LLM integration**: Works with OpenAI, Anthropic, and HuggingFace models via API keys.
- **Code-first agent workflows**: Spin up multi-tool agents in under 50 lines.
- **.env-based credentialing:** Manage API keys with [python-dotenv](https://pypi.org/project/python-dotenv/).
- **DuckDuckGo search tool**: Enrich queries with up-to-date web search.
- **HuggingFace API model support**: Swap in open models.
- **SQL Table Playground**: Simple setup for text-to-SQL experiments via SQLAlchemy.

## Requirements

- Python 3.8+
- `smolagents`  
- `huggingface_hub`
- `python-dotenv`
- `sqlalchemy` (for the text-sql example)

See `requirements.txt` for the minimal required packages.

## Setup

1. **Clone the repo**

   ```bash
   git clone <REPO_URL>
   cd smol_agents
   ```

2. **Create `.env` file**

   ```
   OPENAI_API_KEY=sk-...
   ANTHROPIC_API_KEY=sk-ant-api03-...
   HF_TOKEN=hf_...
   ```

3. **Install dependencies**
   
   ```bash
   pip install -r requirements.txt
   ```

## Example Usage

### Run a SmolAgent with LLM + Web Search:

```python
from smolagents import CodeAgent, DuckDuckGoSearchTool, HfApiModel, LiteLLMModel, OpenAIServerModel
import os
from dotenv import load_dotenv

load_dotenv()

model = OpenAIServerModel(
    model_id="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.2,
    max_tokens=10
)
agent = CodeAgent(
    tools=[DuckDuckGoSearchTool()],
    model=HfApiModel(),  # Or just model=model for OpenAI
)
response = agent.run("How many seconds would it take for a leopard at full speed to run through Pont des Arts?")
print(response)
```

### Text-to-SQL Playground

Check out `text-sql.py` for in-memory SQL table creation and LLM-powered querying:

```bash
python text-sql.py
```

## Directory Structure

- `smol_agent.py` &mdash; Minimal demo of agent usage with OpenAI, Anthropic, and tools.
- `text-sql.py` &mdash; Playground for generative SQL queries on a tables.
- `.env` &mdash; (add your API keys here, **never commit this!**)
- `requirements.txt` &mdash; Required dependencies.

## Environment Variables

Set in your local `.env` file:

- `OPENAI_API_KEY` 
- `ANTHROPIC_API_KEY`
- `HF_TOKEN`

(Needed for respective model classes.)

## Notes

- Make sure never to commit `.env` or your API keys.
- For more info on `smolagents`, see https://github.com/smol-ai/smolagents.

## License

ISC
