# Import the tool decorator from LangChain. This is used to mark Python functions as tools that our AI agent can use.
from langchain.tools import tool

# Import the ChatNVIDIA class to interact with NVIDIA's hosted Large Language Models (LLMs).
from langchain_nvidia_ai_endpoints import ChatNVIDIA

# Import the 'os' module to read environment variables (like API keys) from the operating system.
import os

# Import the 'create_agent' function to combine our AI model, tools, and memory into a reasoning agent.
from langchain.agents import create_agent

# Import the 'TavilySearch' tool which allows our agent to search the web for real-time information.
from langchain_tavily import TavilySearch

# Import 'load_dotenv' to automatically load environment variables from a local '.env' file.
from dotenv import load_dotenv

# Import 'InMemorySaver' to give our agent short-term memory so it can remember previous messages in the conversation.
from langgraph.checkpoint.memory import InMemorySaver

# Load the environment variables from the '.env' file into the system configuration.
load_dotenv()

# Create an in-memory saver instance that will hold our conversation history.
check_pointer = InMemorySaver()

# Set up a configuration dictionary with a unique thread ID. 
# This helps the memory system know which conversation session it is tracking.
config = {"configurable": {"thread_id": "1"}}

# Initialize the NVIDIA AI model client.
client = ChatNVIDIA(
    # The name of the open-weight model we want to use (hosted by NVIDIA NIM).
    model="openai/gpt-oss-120b",
    # Retrieve the NVIDIA API key from the loaded environment variables.
    api_key=os.getenv("NVIDIA_API_KEY"),
    # Temperature controls creativity: 1 is highly creative, while closer to 0 makes it more deterministic.
    temperature=1,
    # Top-p controls cumulative probability selection for token generation.
    top_p=1,
    # The maximum number of tokens (words/characters) the model can generate in a single response.
    max_tokens=4096,
)

# Define our first tool using the '@tool' decorator.
# This registers the function so that the agent can choose to run it when needed.
@tool
def roadmap_research(topic: str) -> str:
    """Research learning roadmaps for specific topics. Use this tool to retrieve comprehensive, step-by-step guides, critical skills to learn, and structured syllabus outlines for any educational or technical domain."""
    
    # Initialize the Tavily Web Search engine with custom settings.
    searcher = TavilySearch(
        # We only want the top 3 most relevant search results.
        max_results=3,
        # 'advanced' search depth does a deeper, more comprehensive web search.
        search_depth="advanced",
        # Retrieve the Tavily API key from the environment variables.
        tavily_api_key=os.getenv("TAVILY_API"),
    )
    
    # Run the search query by appending "learning roadmap guide" to the user's topic.
    result = searcher.invoke(topic + " learning roadmap guide")
    
    # Convert the search results to a string and return it; if nothing was found, return a default message.
    return str(result) if result else "No results found."

# Define our second tool to search YouTube courses.
@tool
def youtube_course_search(query: str) -> str:
    """Search for educational videos and course playlists on YouTube.

    Args:
        query: The search topic or technical course keyword (e.g., 'Machine Learning beginner course').

    Returns:
        A formatted list of matching YouTube videos with titles, descriptions, and links.
    """
    # Import the 'requests' library to make HTTP network calls to the YouTube API.
    import requests

    # Retrieve the YouTube Data API key from our environment variables.
    api_key = os.getenv("YOUTUBE_API_KEY")
    
    # The official Google API URL for YouTube search.
    url = "https://www.googleapis.com/youtube/v3/search"
    
    # Define parameters required by the YouTube Search API.
    params = {
        "part": "snippet",                     # Request video metadata like title, description, and channel info.
        "q": f"{query} full course free",      # Formulate a search query targeting free full courses.
        "type": "video",                       # We only want video results (not channels or playlists).
        "maxResults": 5,                       # Retrieve the top 5 video results.
        "key": api_key                         # Pass our developer API key.
    }

    # Perform the GET HTTP request to YouTube.
    response = requests.get(url, params=params)

    # Check if the API request was successful (HTTP status code 200 means OK).
    if response.status_code == 200:
        # Convert the JSON response into a Python dictionary.
        data = response.json()
        results = []

        # Iterate over all the items (videos) returned in the search results.
        for item in data.get("items", []):
            snippet = item.get("snippet", {})
            video_id = item.get("id", {}).get("videoId")
            title = snippet.get("title")
            description = snippet.get("description")
            # Build the watch URL using the video's unique ID.
            video_url = f"https://www.youtube.com/watch?v={video_id}" if video_id else "N/A"
            
            # Format the title, description, and link nicely as a bullet point.
            results.append(f"- Title: {title}\n  Description: {description}\n  Link: {video_url}")

        # Combine all the formatted video results into a single string separated by double newlines.
        return "\n\n".join(results) if results else "No YouTube courses found."
    else:
        # If the API call failed (e.g., invalid API key, quota limit reached), return the error code.
        return f"YouTube API request failed with status code {response.status_code}."

# Define the system prompt. This acts as instructions or a 'persona' for our AI agent.
# It tells the agent how to act, what tools it has access to, and how to format its replies.
system_prompt = """You are a CourseFinder assistant that helps users discover step-by-step roadmaps and free YouTube video courses.
You have access to these tools:
- roadmap_research: Research structured milestone learning roadmaps
- youtube_course_search: Look up actual high-quality tutorials and full video courses on YouTube
Help the user by outlining a clear syllabus pathway first, then listing specific YouTube courses to follow.
Present results in a clean, readable format with clear sections.
Don't use markdown format."""

# Build and compile the agent.
agent = create_agent(
    model=client,                                            # The LLM model that powers the agent's thinking.
    tools=[roadmap_research, youtube_course_search],         # The list of tools the agent is allowed to call.
    system_prompt=system_prompt,                             # The system instructions.
    checkpointer=check_pointer                               # The conversation memory tracker.
)

# Import the Gradio library. It helps us build a web-based interface for our agent with just a few lines of code.
import gradio as gr

# Define the function that Gradio will run whenever a user types a query and clicks submit.
def coursefinderagent(query):
    # Send the user's message to the agent.
    response = agent.invoke(
        # The agent expects a list of messages. We format the user's query as the input message.
        {"messages": [{"role": "user", "content": query}]},
        # We pass the memory session configuration so the agent remembers the context.
        config=config
    )
    # The agent returns the history of messages. We fetch the very last message (the agent's response)
    # and extract its text content to show on the screen.
    return response["messages"][-1].content

# Set up the Gradio web interface.
demo = gr.Interface(
    fn=coursefinderagent,                                                                 # The Python function to execute.
    inputs=gr.Textbox(lines=4, placeholder="Ask about a topic...", label="Your Query"),   # The input textbox (4 lines tall, with placeholder text).
    outputs=gr.Textbox(lines=15, label="Agent Response"),                                # The output textbox (15 lines tall).
    title="CourseFinder_Agent",                                                           # The title shown at the top of the webpage.
    description="Ask about topic and find related courses."                              # The description text below the title.
)

# Launch the Gradio web server.
# 'debug=True' ensures that any python errors during the web app session are printed to the console.
demo.launch(debug=True)
