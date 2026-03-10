from smolagents import LiteLLMModel
from smolagents import OpenAIServerModel
from smolagents import CodeAgent, DuckDuckGoSearchTool, HfApiModel
import os
from dotenv import load_dotenv

load_dotenv()

messages = [
  {"role": "user", "content": [{"type": "text", "text": "Hello, how are you?"}]}
]

def anthropic_model():
    model = LiteLLMModel(model_id="anthropic/claude-3-5-sonnet-latest", api_key=os.getenv("ANTHROPIC_API_KEY"), temperature=0.2, max_tokens=10)
    return model

def openai_model():
    model = OpenAIServerModel(model_id="gpt-4o-mini", api_key=os.getenv("OPENAI_API_KEY"), temperature=0.2, max_tokens=10)
    return model

# print(anthropic_model())

model = openai_model()
agent = CodeAgent(
    tools=[DuckDuckGoSearchTool()],
    model=HfApiModel(),
    )

response = agent.run("How many seconds would it take for a leopard at full speed to run through Pont des Arts?")
print(response)


