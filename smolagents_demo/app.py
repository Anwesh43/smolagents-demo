from smolagents import InferenceClientModel, WebSearchTool, WikipediaSearchTool
from agent_builder import AgentBuilder
from dotenv import load_dotenv
import os
load_dotenv()

if __name__ == "__main__":
    agentBuilder = AgentBuilder()
    agentBuilder.setModel(InferenceClientModel(token=os.getenv("HF_API_KEY"))).addTool(
        WebSearchTool()).build()
    result = agentBuilder.run(
        "Give average and names of top 10 batsmen in ICC cricket of all time in odi.")
