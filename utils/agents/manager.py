from utils.agents.agent_core import Agent
from utils.agents.selector import SelectorAgent
from utils.agents.loader import LoaderAgent
from utils.agents.analyst import AnalystAgent
import json

# Initialize sub-agents
selector = SelectorAgent()
loader = LoaderAgent()
analyst = AnalystAgent()

def call_data_selector(query):
    """
    Calls the Data Selector Agent to identify relevant data files based on the query.
    
    Args:
        query (str): The user's question or specific query about data.
        
    Returns:
        str: The response from the Data Selector Agent, typically containing filenames.
    """
    return selector.run(query)

def call_data_loader(filename):
    """
    Calls the Data Loader Agent to read the content of a specific file.
    
    Args:
        filename (str): The name of the file to read (as identified by the Selector).
        
    Returns:
        str: The content of the file.
    """
    return loader.run(f"Read the file: {filename}")

def call_analyst(data, question):
    """
    Calls the Analyst Agent to analyze the provided data and answer the question.
    
    Args:
        data (str): The raw data content (e.g., CSV text).
        question (str): The user's question to answer using the data.
        
    Returns:
        str: The analysis result.
    """
    return analyst.run(f"Data:\n{data}\n\nQuestion: {question}")

# Tool definitions for the Manager
manager_tools = [
    {
        "type": "function",
        "function": {
            "name": "call_data_selector",
            "description": "Consult the Data Selector to find out which files contain the information needed.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "The question about what data is needed."}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "call_data_loader",
            "description": "Read a specific file's content. Use this after the Selector has identified the file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string", "description": "The exact filename to read."}
                },
                "required": ["filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "call_analyst",
            "description": "Analyze the loaded data to answer the user's question.",
            "parameters": {
                "type": "object",
                "properties": {
                    "data": {"type": "string", "description": "The content of the data file."},
                    "question": {"type": "string", "description": "The specific question to answer."}
                },
                "required": ["data", "question"]
            }
        }
    }
]

manager_functions = {
    "call_data_selector": call_data_selector,
    "call_data_loader": call_data_loader,
    "call_analyst": call_analyst
}

class ManagerAgent(Agent):
    def __init__(self):
        super().__init__(
            name="Manager",
            instructions="""You are a Manager Agent.
Your goal is to coordinate a team of agents to answer the user's question.
1. First, consult the `call_data_selector` to find out which data is relevant.
2. Then, use `call_data_loader` to get the content of the data.
3. Finally, use `call_analyst` to analyze the data and get the answer.
4. Synthesize the final answer for the user.""",
            tools=manager_tools,
            available_functions=manager_functions
        )
