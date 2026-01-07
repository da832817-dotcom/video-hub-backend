# backend/app/routes/facebook.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_facebook_reels():
    # Facebook Graph API require token, abhi dummy
    return {"data": [{"id": "abc123", "title": "FB Reel 1"}]}
