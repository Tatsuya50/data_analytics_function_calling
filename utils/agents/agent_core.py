from utils.llm_client import get_llm_client, get_model_name, run_conversation
import json

import yaml
import os

# Define path to the prompts YAML file
PROMPTS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data', 'agent_prompts.yaml')

def load_agent_prompts():
    """
    Loads agent prompts from the YAML file.
    """
    if not os.path.exists(PROMPTS_PATH):
        return {}
    
    with open(PROMPTS_PATH, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

class Agent:
    def __init__(self, agent_id, tools=None, available_functions=None):
        prompts = load_agent_prompts()
        agent_config = prompts.get(agent_id, {})
        
        self.name = agent_config.get("name", agent_id)
        self.instructions = agent_config.get("instructions", "No instructions provided.")
        self.tools = tools if tools else []
        self.available_functions = available_functions if available_functions else {}
        self.client = get_llm_client()
        self.model_name = get_model_name()
        self.history = []


    def set_history(self, history):
        """
        Sets the conversation history for the agent.
        """
        self.history = history

    def add_message(self, role, content):
        """
        Adds a message to the agent's history.
        """
        self.history.append({"role": role, "content": content})

    def run(self, message=None):
        """
        Executes the agent with the given message (optional) and returns the response.
        """
        if message:
            self.add_message("user", message)

        # Prepare messages with system instructions
        system_msg = {"role": "system", "content": self.instructions}
        messages_for_llm = [system_msg] + self.history

        # Run conversation using the common LLM client wrapper
        # run_conversation handles the tool calling loop
        response = run_conversation(
            self.client,
            self.model_name,
            messages_for_llm,
            self.tools,
            self.available_functions
        )
        
        # Extract content
        final_content = response.choices[0].message.content
        
        # Add assistant response to history
        self.add_message("assistant", final_content)
        
        return final_content
