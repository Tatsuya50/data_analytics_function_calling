import streamlit as st
import os
from utils.agents.manager import ManagerAgent

# Page configuration
st.set_page_config(
    page_title="Data Analysis AI Assistant (Multi-Agent)",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Data Analysis AI Assistant")
st.markdown("Multi-Agent System: Manager -> Selector -> Loader -> Analyst")

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    try:
        st.session_state.agent = ManagerAgent()
    except Exception as e:
        st.error(f"Failed to initialize Manager Agent: {e}")
        st.stop()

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
        # Re-initialize agent to clear its history too
        try:
             st.session_state.agent = ManagerAgent()
        except:
            pass
        st.rerun()

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "image" in message:
            if os.path.exists(message["image"]):
                 st.image(message["image"], caption="Generated Plot")

# Chat Input
if prompt := st.chat_input("What would you like to know about the data?"):
    # Add user message to state and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call Manager Agent
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            with st.spinner("Agents are working..."):
                # Run the manager agent
                response_text = st.session_state.agent.run(prompt)
            
            message_placeholder.markdown(response_text)
            
            # Check for generated plot
            plot_path = os.path.join("data", "generated_plot.png")
            if os.path.exists(plot_path):
                # Check modification time to ensure it's a new plot (optional logic, 
                # but for now we just show it if it exists and let the user see it)
                # Ideally we would check if it was modified in the last few seconds.
                import time
                if time.time() - os.path.getmtime(plot_path) < 60: # modified in last 60 seconds
                    st.image(plot_path, caption="Generated Plot")
                    st.session_state.messages.append({"role": "assistant", "content": "📊 Generated Chart", "image": plot_path})
            
            # Add assistant response to history
            st.session_state.messages.append({"role": "assistant", "content": response_text})
            
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
