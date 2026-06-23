import os
import requests
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient

load_dotenv()

# Initialize Tavily client
tavily_api = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_weather(city: str) -> str:
    """Get current weather of a city"""
    API_KEY = os.getenv("OPENWEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        temp = data["main"]["temp"]
        conditions = data["weather"][0]["description"]
        
        return f"The current weather in {city} is {temp}°C with {conditions}."
    except requests.exceptions.RequestException as e: 
        return f"Failed to fetch weather data for {city}. Error: {str(e)}"
    except KeyError:
        return f"Could not parse weather details. Check if the city name '{city}' is correct."

@tool
def get_news(city: str) -> str:
    """Get the latest news about a specific city."""
    try:
        response = tavily_api.search(
            query=f"latest news about {city}",
            topic="news",
            max_results=1,
            search_depth="basic",
        )
        
        results = response.get("results", [])
        if not results:
            return f"No recent news found for {city}."
            
        news_summary = f"Latest news for {city}:\n\n"
        for idx, article in enumerate(results, start=1):
            title = article.get("title", "No Title")
            content = article.get("content", "No summary available.")
            news_summary += f"{idx}. {title}\n   Summary: {content}\n\n"
            
        return news_summary.strip()
        
    except Exception as e:
        return f"Failed to fetch news for {city}. Tavily API Error: {str(e)}"