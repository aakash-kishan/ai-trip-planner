import os
from langchain_tavily import TavilySearch
from langchain_google_community import GooglePlacesTool, GooglePlacesAPIWrapper


class PlaceSearch:
    """
    Unified Place Search Tool:
    - Uses Google Places API if GPLACES_API_KEY is provided and valid.
    - Falls back to TavilySearch otherwise.
    """
    def __init__(self):
        gplaces_key = os.getenv("GPLACES_API_KEY")
        self.use_google = bool(gplaces_key)

        if self.use_google:
            try:
                print("Using Google Places API for place searches.")
                self.tool = GooglePlaceSearchTool(api_key=gplaces_key)
            except Exception as e:
                print(f"GooglePlacesTool init failed ({e}). Falling back to Tavily.")
                self.tool = TavilyPlaceSearchTool()
                self.use_google = False
        else:
            print("GPLACES_API_KEY not found. Using TavilyPlaceSearchTool instead.")
            self.tool = TavilyPlaceSearchTool()

    def search_attractions(self, place: str):
        if self.use_google:
            try:
                return self.tool.google_search_attractions(place)
            except Exception as e:
                print(f"Google search_attractions failed: {e}")
                return self.tool.tavily_search_attractions(place)
        else:
            return self.tool.tavily_search_attractions(place)

    def search_restaurants(self, place: str):
        if self.use_google:
            try:
                return self.tool.google_search_restaurants(place)
            except Exception as e:
                print(f"Google search_restaurants failed: {e}")
                return self.tool.tavily_search_restaurants(place)
        else:
            return self.tool.tavily_search_restaurants(place)

    def search_activity(self, place: str):
        if self.use_google:
            try:
                return self.tool.google_search_activity(place)
            except Exception as e:
                print(f"Google search_activity failed: {e}")
                return self.tool.tavily_search_activity(place)
        else:
            return self.tool.tavily_search_activity(place)

    def search_transportation(self, place: str):
        if self.use_google:
            try:
                return self.tool.google_search_transportation(place)
            except Exception as e:
                print(f"Google search_transportation failed: {e}")
                return self.tool.tavily_search_transportation(place)
        else:
            return self.tool.tavily_search_transportation(place)

    def search_tool_list(self):
        """
        Returns a list of all "tool" callables for the agent.
        This allows GraphBuilder to include them in the graph.
        """
        return [
            self.search_attractions,
            self.search_restaurants,
            self.search_activity,
            self.search_transportation
        ]


class GooglePlaceSearchTool:
    def __init__(self, api_key: str):
        self.places_wrapper = GooglePlacesAPIWrapper(gplaces_api_key=api_key)
        self.places_tool = GooglePlacesTool(api_wrapper=self.places_wrapper)

    def google_search_attractions(self, place: str):
        return self.places_tool.run(f"top attractive places in and around {place}")

    def google_search_restaurants(self, place: str):
        return self.places_tool.run(f"top 10 restaurants and eateries in and around {place}")

    def google_search_activity(self, place: str):
        return self.places_tool.run(f"activities in and around {place}")

    def google_search_transportation(self, place: str):
        return self.places_tool.run(f"available modes of transportations in {place}")


class TavilyPlaceSearchTool:
    def __init__(self):
        pass

    def tavily_search_attractions(self, place: str):
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"top attractive places in and around {place}"})
        return result.get("answer") if isinstance(result, dict) else result

    def tavily_search_restaurants(self, place: str):
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"top 10 restaurants and eateries in and around {place}"})
        return result.get("answer") if isinstance(result, dict) else result

    def tavily_search_activity(self, place: str):
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"activities in and around {place}"})
        return result.get("answer") if isinstance(result, dict) else result

    def tavily_search_transportation(self, place: str):
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"available modes of transportations in {place}"})
        return result.get("answer") if isinstance(result, dict) else result
