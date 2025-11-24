from crewai import crew, Process
from agents import blog_researcher, blog_writer
from tasks import research_task,writing_task

# Froming the tech focused crew with some enhanced configurations

crew = crew(
    agents = [blog_researcher, blog_writer],
    tasks = [research_task, writing_task],
    process = Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True
)

# Start the task execution process with enhanced feedback

result=crew.kickoff(input={'topic': 'AI vs ML vs DL vs Data Science'})
print(result)
