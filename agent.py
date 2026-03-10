import os
import logging
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.plan_and_execute import PlanAndExecute, load_agent_executor, load_chat_planner
from tools import tools

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Verbose logging for LangChain components
from langchain_core.globals import set_debug
set_debug(True) 

# Load environment variables
load_dotenv()

from prefect import task, flow

@task(name="Initialize Agent")
def create_agent():
    # Initialize the LLM (Gemini)
    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0)

    # Load the planner
    planner = load_chat_planner(llm)

    # Load the executor
    executor = load_agent_executor(llm, tools, verbose=True)

    # Create the agent
    agent = PlanAndExecute(planner=planner, executor=executor, verbose=True)
    
    return agent

@flow(name="Agentic AI Planning Flow")
def run_agent_flow(user_goal: str):
    logger.info(f"Starting flow for goal: {user_goal}")
    agent = create_agent()
    response = agent.invoke({"input": user_goal})
    return response
