from utils.agents.agent_core import Agent
from utils.data_tools import tools_schema, available_functions

class AnalystAgent(Agent):
    def __init__(self):
        # Filter tools to only include generate_plot
        analyst_tools = [t for t in tools_schema if t['function']['name'] == 'generate_plot']
        
        super().__init__(
            agent_id="analyst",
            tools=analyst_tools,
            available_functions=available_functions
        )

