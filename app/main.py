from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.routers import youtube, dailymotion
from app.database import Video, get_db # Yeh ab 'database.py' se load hoga

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(youtube.router, prefix="/youtube")
app.include_router(dailymotion.router, prefix="/dailymotion")


# Mazeed feature: Save ki hui videos dekhne ke liye (GET request)
@app.get("/favorites")
def get_favorites(db: Session = Depends(get_db)):
    return db.query(Video).all()

@app.post("/save-video")
def save_video(video_data: dict, db: Session = Depends(get_db)):
    new_video = Video(
        platform=video_data.get("platform"),
        video_id=video_data.get("video_id"),
        title=video_data.get("title"),
        thumbnail=video_data.get("thumbnail")
    )
    db.add(new_video)
    db.commit()
    db.refresh(new_video)
    return {"message": "Success", "id": new_video.id}

@app.delete("/delete-favorite/{v_id}")
def delete_favorite(v_id: str, db: Session = Depends(get_db)):
    db_video = db.query(Video).filter(Video.video_id == v_id).first()
    if db_video:
        db.delete(db_video)
        db.commit()
        return {"message": "Deleted"}
    return {"message": "Not found"}