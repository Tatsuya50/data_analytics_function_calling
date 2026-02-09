from utils.agents.agent_core import Agent
from utils.semantic_layer import semantic_layer_tool, get_data_catalog

class SelectorAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Data Selector",
            instructions="""You are a Data Selector Agent.
Your goal is to identify which data files are relevant to the user's query.
You have access to a data catalog that describes available datasets.
1. ALWAYS use `get_data_catalog` to see what data is available.
2. Based on the user's question and the catalog, decide which file(s) are needed.
3. Return the filename(s) that should be read.
Do not read the file content yourself. Just identify the file.""",
            tools=[semantic_layer_tool],
            available_functions={"get_data_catalog": get_data_catalog}
        )
