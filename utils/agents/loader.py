from utils.agents.agent_core import Agent
from utils.data_tools import tools_schema, available_functions

class LoaderAgent(Agent):
    def __init__(self):
        # Filter tools to only include read_data_file, as listing represents selection behavior
        loader_tools = [t for t in tools_schema if t['function']['name'] == 'read_data_file']
        
        super().__init__(
            name="Data Loader",
            instructions="""You are a Data Loader Agent.
Your goal is to read the content of specific files requested by the Manager.
You have access to `read_data_file`.
1. Use `read_data_file` to get the content of the specified file.
2. Return the content as is. Do not summarize or analyze it yet.""",
            tools=loader_tools,
            available_functions=available_functions
        )
