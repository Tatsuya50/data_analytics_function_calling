from utils.agents.agent_core import Agent
from utils.semantic_layer import semantic_layer_tool, get_data_catalog

class SelectorAgent(Agent):
    def __init__(self):
        super().__init__(
            agent_id="selector",
            tools=[semantic_layer_tool],
            available_functions={"get_data_catalog": get_data_catalog}
        )

