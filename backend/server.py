from fastapi import FastAPI, APIRouter, HTTPException, Cookie, Response
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone, timedelta
import httpx

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Models
class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    email: str
    name: str
    picture: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Session(BaseModel):
    model_config = ConfigDict(extra="ignore")
    session_token: str
    user_id: str
    expires_at: datetime
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Topic(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    name: str
    description: str
    icon: str
    lessons_count: int
    challenges_count: int

class Lesson(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    topic_id: str
    title: str
    content: str
    examples: List[dict]
    tips: List[str]
    order: int

class Challenge(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    topic_id: str
    question: str
    options: List[str]
    correct_answer: int
    explanation: str
    difficulty: str
    time_limit: int  # in seconds

class UserProgress(BaseModel):
    model_config = ConfigDict(extra="ignore")
    user_id: str
    topic_id: str
    completed_lessons: List[str] = []
    completed_challenges: List[str] = []
    quiz_scores: List[dict] = []
    time_spent: int = 0  # in seconds
    last_accessed: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class QuizSubmission(BaseModel):
    challenge_id: str
    selected_answer: int
    time_taken: int

class ProgressUpdate(BaseModel):
    topic_id: str
    lesson_id: Optional[str] = None
    challenge_id: Optional[str] = None
    time_spent: Optional[int] = None

# Auth Helper
async def get_current_user(session_token: Optional[str] = Cookie(None), authorization: Optional[str] = None) -> Optional[User]:
    token = session_token
    if not token and authorization:
        token = authorization.replace("Bearer ", "")
    
    if not token:
        return None
    
    session = await db.sessions.find_one({"session_token": token}, {"_id": 0})
    if not session:
        return None
    
    if datetime.fromisoformat(session['expires_at']) < datetime.now(timezone.utc):
        await db.sessions.delete_one({"session_token": token})
        return None
    
    user = await db.users.find_one({"id": session['user_id']}, {"_id": 0})
    return User(**user) if user else None

# Auth Routes
@api_router.post("/auth/session")
async def process_session(session_id: str, response: Response):
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                "https://demobackend.emergentagent.com/auth/v1/env/oauth/session-data",
                headers={"X-Session-ID": session_id},
                timeout=10.0
            )
            resp.raise_for_status()
            data = resp.json()
        
        # Check if user exists
        existing_user = await db.users.find_one({"email": data['email']}, {"_id": 0})
        
        if not existing_user:
            # Create new user
            user_data = {
                "id": data['id'],
                "email": data['email'],
                "name": data['name'],
                "picture": data.get('picture'),
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            await db.users.insert_one(user_data)
        
        # Create session
        session_data = {
            "session_token": data['session_token'],
            "user_id": data['id'],
            "expires_at": (datetime.now(timezone.utc) + timedelta(days=7)).isoformat(),
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.sessions.insert_one(session_data)
        
        # Set cookie
        response.set_cookie(
            key="session_token",
            value=data['session_token'],
            httponly=True,
            secure=True,
            samesite="none",
            path="/",
            max_age=7 * 24 * 60 * 60
        )
        
        return {"success": True, "user": data}
    
    except Exception as e:
        logger.error(f"Session processing error: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.get("/auth/me")
async def get_me(session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(session_token=session_token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return user

@api_router.post("/auth/logout")
async def logout(response: Response, session_token: Optional[str] = Cookie(None)):
    if session_token:
        await db.sessions.delete_one({"session_token": session_token})
    response.delete_cookie(key="session_token", path="/")
    return {"success": True}

# Topics Routes
@api_router.get("/topics", response_model=List[Topic])
async def get_topics():
    topics = await db.topics.find({}, {"_id": 0}).to_list(100)
    return topics

@api_router.get("/topics/{topic_id}/lessons", response_model=List[Lesson])
async def get_lessons(topic_id: str):
    lessons = await db.lessons.find({"topic_id": topic_id}, {"_id": 0}).sort("order", 1).to_list(100)
    return lessons

@api_router.get("/topics/{topic_id}/challenges", response_model=List[Challenge])
async def get_challenges(topic_id: str):
    challenges = await db.challenges.find({"topic_id": topic_id}, {"_id": 0}).to_list(100)
    return challenges

# Progress Routes
@api_router.get("/progress")
async def get_progress(session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(session_token=session_token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    progress = await db.progress.find({"user_id": user.id}, {"_id": 0}).to_list(100)
    return progress

@api_router.post("/progress/update")
async def update_progress(data: ProgressUpdate, session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(session_token=session_token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    progress = await db.progress.find_one({"user_id": user.id, "topic_id": data.topic_id}, {"_id": 0})
    
    if not progress:
        progress = {
            "user_id": user.id,
            "topic_id": data.topic_id,
            "completed_lessons": [],
            "completed_challenges": [],
            "quiz_scores": [],
            "time_spent": 0,
            "last_accessed": datetime.now(timezone.utc).isoformat()
        }
    
    if data.lesson_id and data.lesson_id not in progress.get("completed_lessons", []):
        progress.setdefault("completed_lessons", []).append(data.lesson_id)
    
    if data.challenge_id and data.challenge_id not in progress.get("completed_challenges", []):
        progress.setdefault("completed_challenges", []).append(data.challenge_id)
    
    if data.time_spent:
        progress["time_spent"] = progress.get("time_spent", 0) + data.time_spent
    
    progress["last_accessed"] = datetime.now(timezone.utc).isoformat()
    
    await db.progress.update_one(
        {"user_id": user.id, "topic_id": data.topic_id},
        {"$set": progress},
        upsert=True
    )
    
    return {"success": True, "progress": progress}

@api_router.post("/quiz/submit")
async def submit_quiz(submission: QuizSubmission, session_token: Optional[str] = Cookie(None)):
    user = await get_current_user(session_token=session_token)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    challenge = await db.challenges.find_one({"id": submission.challenge_id}, {"_id": 0})
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")
    
    is_correct = challenge['correct_answer'] == submission.selected_answer
    
    # Update progress
    progress = await db.progress.find_one({"user_id": user.id, "topic_id": challenge['topic_id']}, {"_id": 0})
    
    if not progress:
        progress = {
            "user_id": user.id,
            "topic_id": challenge['topic_id'],
            "completed_lessons": [],
            "completed_challenges": [],
            "quiz_scores": [],
            "time_spent": 0
        }
    
    quiz_result = {
        "challenge_id": submission.challenge_id,
        "is_correct": is_correct,
        "time_taken": submission.time_taken,
        "attempted_at": datetime.now(timezone.utc).isoformat()
    }
    
    progress.setdefault("quiz_scores", []).append(quiz_result)
    
    if is_correct and submission.challenge_id not in progress.get("completed_challenges", []):
        progress.setdefault("completed_challenges", []).append(submission.challenge_id)
    
    progress["last_accessed"] = datetime.now(timezone.utc).isoformat()
    
    await db.progress.update_one(
        {"user_id": user.id, "topic_id": challenge['topic_id']},
        {"$set": progress},
        upsert=True
    )
    
    return {
        "is_correct": is_correct,
        "explanation": challenge['explanation'],
        "correct_answer": challenge['correct_answer']
    }

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
