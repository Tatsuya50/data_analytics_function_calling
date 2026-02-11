from utils.agents.agent_core import Agent

class AnalystAgent(Agent):
    def __init__(self):
        super().__init__(
            agent_id="analyst",
            tools=[],
            available_functions={}
        )

