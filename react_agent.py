from langchain_classic.agents import AgentExecutor,create_react_agent,create_tool_calling_agent
from langchain_classic import hub
from langchain_google_genai import ChatGoogleGenerativeAI
import requests
from langchain_core.tools import tool,render_text_description
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from langsmith import Client
from langchain_google_community import GmailToolkit

load_dotenv()

@tool
def get_coordinates(city_name: str) -> dict:
    """Converts a city name into latitude and longitude coordinates safely."""
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
    response = requests.get(url).json()
    
    results = response.get("results")
    if not results or len(results) == 0:
        return {"error": f"City '{city_name}' not found."}
        
    # FIX: Extract the first dictionary element out of the results list
    first_match = results[0] 
    
    return {
        "name": first_match.get("name"),
        "country": first_match.get("country"),
        "latitude": first_match.get("latitude"),
        "longitude": first_match.get("longitude")
    }

class WeatherInputSchema(BaseModel):
    lat: float = Field(description="The latitude coordinate of the location")
    lon: float = Field(description="The longitude coordinate of the location")

@tool(args_schema=WeatherInputSchema)
def get_weather(lat: float, lon: float) -> dict[dict]:
    """Fetches current temperature and windspeed using coordinates."""
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(url).json()
    return response

client = Client()
prompt = client.pull_prompt('hwchase17/react',dangerously_pull_public_prompt=True)

tools = [get_coordinates, get_weather].extent(GmailToolkit.get_tools()) 
prompt = prompt.partial(
    tools=render_text_description(tools),
    tool_names=", ".join([t.name for t in tools])
)

# agent = create_react_agent(
agent = create_tool_calling_agent(
    llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash'),
    tools = tools,
    prompt = prompt
)
agent_executor = AgentExecutor(
    agent=agent,
    tools = tools,
    verbose=True
)

user_query = 'Can you read my most recent email'
response = agent_executor.invoke({'input':user_query})
print(response)