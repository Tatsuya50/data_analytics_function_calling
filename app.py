import streamlit as st
import os
from utils.llm_client import get_llm_client, get_model_name, run_conversation
from utils.data_tools import tools_schema, available_functions

# Page configuration
st.set_page_config(
    page_title="Data Analysis AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Data Analysis AI Assistant")
st.markdown("Folder data analysis using Azure OpenAI / OpenAI & Function Calling")

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar for configuration check
with st.sidebar:
    st.header("Configuration")
    if os.path.exists(".env"):
        st.success("✅ .env file found")
    else:
        st.error("❌ .env file missing")
        st.info("Please rename .env.example to .env and set your API keys.")

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Check for LLM credentials
try:
    client = get_llm_client()
    model_name = get_model_name()
    if not model_name:
        st.error("Model name not set in .env (AZURE_OPENAI_DEPLOYMENT_NAME or OPENAI_MODEL_NAME)")
        st.stop()
except Exception as e:
    st.error(f"Error initializing LLM Client: {e}")
    st.stop()

# Display chat messages
for message in st.session_state.messages:
    if message["role"] == "user":
        with st.chat_message("user"):
            st.markdown(message["content"])
    elif message["role"] == "assistant":
        if message.get("content"):
            with st.chat_message("assistant"):
                st.markdown(message["content"])
        
        if message.get("tool_calls"):
            # This is an assistant message requesting tool calls
            with st.chat_message("assistant"):
                with st.expander("🛠️ Function Calls"):
                    for tool_call in message["tool_calls"]:
                        st.code(f"{tool_call['function']['name']}({tool_call['function']['arguments']})")

    elif message["role"] == "tool":
        # Tool outputs
        with st.chat_message("assistant"):
             with st.expander(f"📄 Result: {message['name']}"):
                st.code(message["content"])


# Chat Input
if prompt := st.chat_input("What would you like to know about the data?"):
    # Add user message to state and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call Azure OpenAI
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        initial_msg_count = len(st.session_state.messages)
        
        try:
            # Prepare messages for API (convert streamlit format to OpenAI format if needed, 
            # but we are storing in compatible format mostly)
            # Filter out tool outputs from previous turns if necessary to keep context clean? 
            # Actually, we need to keep tool outputs for context.
            
            # Simple wrapper to handle the function calling loop
            # Note: run_conversation handles the tool calls and returns the final response object
            response = run_conversation(
                client, 
                model_name, 
                st.session_state.messages, 
                tools_schema, 
                available_functions
            )
            
            # Extract content from final response
            final_content = response.choices[0].message.content
            message_placeholder.markdown(final_content)
            
            # Add assistant response to history
            st.session_state.messages.append({"role": "assistant", "content": final_content})
            
            # If tool calls happened, rerun to show the full conversation tree
            if len(st.session_state.messages) > initial_msg_count + 2:
                st.rerun()
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
