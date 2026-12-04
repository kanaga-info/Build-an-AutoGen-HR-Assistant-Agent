import asyncio
import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


# --------------------------------------------------
# ENVIRONMENT CONFIGURATION
# --------------------------------------------------

load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is not configured.")


# --------------------------------------------------
# MAIN ASYNC FUNCTION
# --------------------------------------------------

async def main():

    # Initialize the OpenAI model client
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini"
    )

    try:
        # Create the HR Assistant Agent
        agent = AssistantAgent(
            name="hr_assistant",
            model_client=model_client,
            system_message="You are an HR assistant."
        )

        # Define the user task
        task = (
            "Write a job description for a Junior Python Developer. "
            "Provide exactly five numbered lines, with one sentence "
            "per line. Cover responsibilities, technical skills, "
            "experience, collaboration, and learning opportunities. "
            "Do not include a heading, introduction, or conclusion."
        )

        # Execute the agent and display the response
        await Console(agent.run_stream(task=task))

    finally:
        # Close the model client
        await model_client.close()


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())

