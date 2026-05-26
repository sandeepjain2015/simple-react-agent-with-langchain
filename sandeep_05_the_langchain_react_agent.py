from langchain.agents import create_agent
from sandeep_utils import calculator, get_llm, weather

# Create LLM
llm = get_llm()

# Create ReAct Agent
agent = create_agent(
    model=llm,
    tools=[calculator, weather]
)

# User Input
query = "What is 100 + 200/2 and weather in Delhi?"

# Run Agent
response = agent.invoke({
    "messages": [{"role": "user", "content": query}]
})

# Final Output
final_answer = response["messages"][-1].content

print(final_answer)
