import asyncio

import pandas as pd
from agents import Agent, Runner, set_tracing_disabled,SQLiteSession,function_tool
from agentic_app_quickstart.examples.helpers import get_model
from tools import describe_column,data
import gradio as gr

from agent import *
set_tracing_disabled(True)
session = SQLiteSession(session_id=124)

agents = {
    "selector": agent_selector,
    "loader": loader_agent,
    "employee": employee_agent,
    "sales": sales_agent,
    "weather": weather_agent,
}

# Add handoff tools to agents
agent_selector.handoffs = [loader_agent, employee_agent, sales_agent, weather_agent]
loader_agent.handoffs = [agent_selector, employee_agent, sales_agent, weather_agent]
weather_agent.handoffs = [agent_selector, loader_agent]
sales_agent.handoffs = [agent_selector, loader_agent]
employee_agent.handoffs = [agent_selector, loader_agent]

# Agent registry for easy lookup


async def run_conversation_with_handoffs(message, history):
    """
    Main conversation loop that handles agent handoffs.

    This function:
    1. Starts with the agent selector
    2. Processes user input
    3. Checks if agent wants to handoff to another agent
    4. Switches agents as needed
    5. Continues the conversation with the new agent
    """
    # print("Welcome to our Multi-Agent Data Analysis Service!")

    # Show which agent is currently active

    # # Get user input
     # user_input = input("You: ")

    # Check if user wants to exit
    # if message.lower() in ["quit", "exit", "bye"]:
    #     print("Thank you for contacting us. Goodbye! 👋")
    #     break
    try:
            # Run the current agent
        result = await Runner.run(starting_agent=current_agent, input=message,session=session )
        response = result.final_output
        user_friendly_response = await Runner.run(starting_agent=communication_agent, input=f"Reformat this for a general audience: {response}")
        # Display the agent's response
        # print(f"Agent: {response}\n")
        return user_friendly_response.final_output
    except Exception as e:
        return f"❌ An error occurred"
        # print("Please try again.\n")


# async def main(message, history):
#     """
#     Main function that demonstrates the handoff system.
#     """
#     return await run_conversation_with_handoffs(message, history)

# if __name__ == "__main__":
#
#     asyncio.run(main())


current_agent_name = "selector"  # Start with reception
current_agent = agents[current_agent_name]
# Launch Gradio UI
ui = gr.ChatInterface(
    fn=run_conversation_with_handoffs,
    title="Data Analyst Agent Chatbot",
    description="Ask anything, and let the Employee/Weather/Sales agents help you!",
    theme="default",
)

ui.launch(server_name="0.0.0.0", server_port=8000)