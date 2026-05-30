from smolagents import CodeAgent, DuckDuckGoSearchTool, InferenceClientModel
model = InferenceClientModel(model_id="Qwen/Qwen2.5-Coder-32B-Instruct",
    max_tokens=100,
    temperature=0.5,)
agent = CodeAgent(
    model=model,
    tools=[DuckDuckGoSearchTool()],
    max_steps=2,
    verbosity_level=1,
)

result = agent.run(
    "Research the latest developments in running LLMs on Kubernetes. "
    "Summarize the top 3 findings with sources."
)

print(result)