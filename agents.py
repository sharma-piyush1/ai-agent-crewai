from crewai import Agent
from tools import yt_tool
import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"] = "gpt-4-0125-preview"

llm=os.environ["OPENAI_MODEL_NAME"]

# Create a senior blog content researcher

blog_researcher = Agent(
    role='Blog Researcher from Youtube Videos',
    goal='Get the relevant video content for the topic{topic} from the YT Channel',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding AI, Data Science Videos, Machine Learning and Generative AI and providing suggestions "
    ),
    tools=[],
    llm=llm,
    allow_delegation=True
)

# Create a Senior Blog Writer Agent with YT tool

blog_writer = Agent(
    role='Blog_Writer',
    goal='Narrate compelling tech stories about the video{topic} from YT channel',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and eductae, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[],
    llm=llm,
    allow_delegation=False
)