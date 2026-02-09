import os
import json
from openai import AzureOpenAI, OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_llm_client():
    """
    Initializes and returns an Azure OpenAI or OpenAI client based on API_TYPE.
    """
    api_type = os.getenv("API_TYPE", "azure").lower()
    
    if api_type == "azure":
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")
        
        if not api_key or not api_base:
            raise ValueError("Azure OpenAI API Key and Endpoint must be set in .env file.")

        return AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=api_base
        )
    
    elif api_type == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY must be set in .env file for OpenAI usage.")
            
        return OpenAI(api_key=api_key)
    
    else:
        raise ValueError(f"Unsupported API_TYPE: {api_type}. Use 'azure' or 'openai'.")

def get_model_name():
    """
    Returns the deployment name (Azure) or model name (OpenAI) from environment variables.
    """
    api_type = os.getenv("API_TYPE", "azure").lower()
    
    if api_type == "azure":
        return os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    elif api_type == "openai":
        return os.getenv("OPENAI_MODEL_NAME", "gpt-4-turbo")
    else:
        return None

def run_conversation(client, model_name, messages, tools, available_functions):
    """
    Handles the conversation loop with Function Calling support.
    """
    MAX_ITERATIONS = 5
    iteration = 0

    while iteration < MAX_ITERATIONS:
        # Ask the model
        response = client.chat.completions.create(
            model=model_name,
            messages=messages,
            tools=tools,
            tool_choice="auto", 
        )
        
        response_message = response.choices[0].message
        tool_calls = response_message.tool_calls
        
        # If no tool calls, return the response (final answer)
        if not tool_calls:
            return response
            
        # If there are tool calls, execute them and continue the loop
        # Extend conversation with assistant's reply
        messages.append(response_message.model_dump())
        
        for tool_call in tool_calls:
            function_name = tool_call.function.name
            function_to_call = available_functions.get(function_name)
            function_args = json.loads(tool_call.function.arguments)
            
            if function_to_call:
                print(f"Calling function: {function_name} with args: {function_args}")
                try:
                    function_response = function_to_call(**function_args)
                except Exception as e:
                    function_response = f"Error executing function {function_name}: {str(e)}"
                
                # Extend conversation with function response
                messages.append(
                    {
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": str(function_response),
                    }
                )
        
        iteration += 1
        
    return response
