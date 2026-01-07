from fastapi import APIRouter
import requests
# Line 4 ko badal kar ye karein:
from app.utils import refine_query_by_language 

router = APIRouter()

@router.get("/search")
def search_dailymotion(q: str = "trending", page: int = 1, lang: str = "en"):
    smart_q = refine_query_by_language(q, lang)
    
    url = "https://api.dailymotion.com/videos"
    params = {
        "search": smart_q, 
        "page": page,
        "limit": 12,
        "fields": "id,title,thumbnail_480_url,description,url",
        "localization": lang 
    }
    
    print(f"DEBUG: Smart Search for: {smart_q}")
    
    response = requests.get(url, params=params)
    return response.json()