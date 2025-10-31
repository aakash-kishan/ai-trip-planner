import os
from utils.place_info_search import PlaceSearch
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv

class PlaceSearchTool:
    
    def __init__(self):
        load_dotenv()
        self.place_search = PlaceSearch()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the place search tool using langchain @tool decorators"""
        
        @tool
        def search_attractions(place: str) -> str:
            """Search attractions of a place"""
            return self.place_search.search_attractions(place)
        
        @tool
        def search_restaurants(place: str) -> str:
            """Search restaurants of a place"""
            return self.place_search.search_restaurants(place)
        
        @tool
        def search_activities(place: str) -> str:
            """Search activities of a place"""
            return self.place_search.search_activity(place)
        
        @tool
        def search_transportation(place: str) -> str:
            """Search transportation of a place"""
            return self.place_search.search_transportation(place)
        
        return [search_attractions, search_restaurants, search_activities, search_transportation]
