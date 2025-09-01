from crewai import Agent

# create a senior blog content researcher
blog_researcher = Agent(
    role = 'Blog Researcher from Youtube Videos',
    goal = 'get the  relevant video content for the topic{topic} from Yt chanenel',
    verbose = True,
    memory = True,
    backstory=(
        "Expert in understanding videos in AI, Data Science, Machine Learning, and related fields."
    ),
    tools = [],
    allow_delegation=True
)

# create a senior blog writer agent with yt tool

blog_writer = Agent(
    role = 'Writer',
    goal = 'Narrate compelling tech stories about the video {topic} from the YT channel',
    verbose = True,
    memory = True,
    backstory=(
        "With a flair for simplyfying complex topics, you craft engaging narratives that resonate with tech enthusiasts. "
    ),
    tools = [],
    allow_delegation=False
)