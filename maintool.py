import sys
import os

# Add project root to sys.path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

# Now import tools as a package
from tool.data_tool import dataset_summary, total_revenue

from agno.agent import Agent
from agno.models.ollama import Ollama

# Initialize model
model = Ollama(id="Gemma3:4b")

# Initialize agent with tools
agent = Agent(
    model=model,
    tools=[dataset_summary, total_revenue],
    instructions="""
You are a professional data analyst assistant.
When the user asks about revenue, totals, dataset statistics, or sales analysis,
you MUST use the available tools instead of guessing.
"""
)

print("AI Data Analyst is ready! (type 'exit' to quit)")

while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = agent.run(user_input)
    print("\nAI:", response.content)