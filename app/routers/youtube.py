from fastapi import APIRouter
import requests

router = APIRouter()

API_KEY = "AIzaSyDCAim0T5QVbrjy_TCaoY7oLAWzUER5Arg" # <--- CHECK THIS TWICE

@router.get("/search")
def search_youtube(q: str = "trending", pageToken: str = "", lang: str = "en"):
    url = "https://www.googleapis.com/youtube/v3/search"
    
    # Logic: If query is empty or trending, we add the language name to the query
    # because YouTube relevanceLanguage filter is too weak on its own.
    search_query = q if q and q.strip() != "" else "trending"
    if lang != "en":
        lang_map = {"hi": "hindi", "es": "spanish", "fr": "french", "de": "german"}
        search_query = f"{search_query} {lang_map.get(lang, '')}"

    params = {
        "part": "snippet",
        "q": search_query,
        "type": "video",
        "maxResults": 5,
        "pageToken": pageToken,
        "key": API_KEY,
        "relevanceLanguage": lang # Keep it, but search_query does the heavy lifting now
    }

    try:
        print(f"DEBUG: Fetching YouTube for: {search_query} in {lang}")
        response = requests.get(url, params=params)
        data = response.json()

        # ROOT CAUSE CHECK: If API Key is wrong or Quota is full
        if "error" in data:
            print(f"CRITICAL ERROR: {data['error']['message']}")
            return {"items": [], "nextPageToken": "", "error": data['error']['message']}

        # FALLBACK: If 0 results, try one last time with NO language filter
        if not data.get("items"):
            print("DEBUG: 0 results with filter, trying raw search...")
            params.pop("relevanceLanguage", None)
            response = requests.get(url, params=params)
            data = response.json()

        return {
            "items": data.get("items", []),
            "nextPageToken": data.get("nextPageToken", "")
        }
    except Exception as e:
        print(f"SERVER ERROR: {str(e)}")
        return {"items": [], "nextPageToken": "", "error": str(e)}