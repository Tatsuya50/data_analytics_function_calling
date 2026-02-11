from utils.agents.agent_core import Agent
from utils.data_tools import tools_schema, available_functions

class LoaderAgent(Agent):
    def __init__(self):
        # Filter tools to only include read_data_file, as listing represents selection behavior
        loader_tools = [t for t in tools_schema if t['function']['name'] == 'read_data_file']
        
        super().__init__(
            agent_id="loader",
            tools=loader_tools,
            available_functions=available_functions
        )

