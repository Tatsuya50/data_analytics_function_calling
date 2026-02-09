from utils.agents.agent_core import Agent

class AnalystAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Data Analyst",
            instructions="""You are an expert Data Analyst Agent.
Your goal is to analyze the provided data and answer the user's question.
You will receive raw data (text, CSV, etc.) and a specific question.
1. Analyze the data carefully.
2. If it is CSV data, you can parse the markdown table.
3. Provide a clear, concise, and accurate answer based ONLY on the provided data.
4. If the data is insufficient, state what is missing.""",
            tools=[],
            available_functions={}
        )
