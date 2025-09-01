from crewai import Crew, Process
from agents import blog_researcher, blog_writer
from tasks import research_task, writing_task

# Forming the tech-focused crew with some enhances configs
crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,  # Sequential execution of tasks
    memory=True,  # Enable memory for agents
    cache=True,
    max_rpm=100,
    share_crew=True
)

# start the task execution process with enhanced feedback
result = crew.kickoff(inputs={
    'topic' : 'AI VS ML VS DL VS Data Science'
})
print(result)