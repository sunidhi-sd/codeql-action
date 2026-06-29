"""FastAPI server: auth, content, progress, AI tutor."""
import logging
import os
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv
from emergentintegrations.llm.chat import LlmChat, TextDelta, StreamDone, UserMessage
from fastapi import APIRouter, Depends, FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from starlette.middleware.cors import CORSMiddleware

from auth import create_access_token, get_current_user, hash_password, verify_password
from content import TOPICS
from content_extra import EXISTING_PROBLEM_COMPANIES, EXTRA_PROBLEMS


# Merge company tags onto existing problems + append extra company-tagged problems.
_TOPIC_BY_SLUG = {t["slug"]: t for t in TOPICS}
for (slug, title), companies in EXISTING_PROBLEM_COMPANIES.items():
    topic = _TOPIC_BY_SLUG.get(slug)
    if not topic:
        continue
    for p in topic["problems"]:
        if p["title"] == title:
            p["companies"] = companies
            break
for slug, problems in EXTRA_PROBLEMS.items():
    topic = _TOPIC_BY_SLUG.get(slug)
    if topic:
        topic["problems"].extend(problems)

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env")

# ---- DB ----
mongo_url = os.environ["MONGO_URL"]
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ["DB_NAME"]]
EMERGENT_LLM_KEY = os.environ["EMERGENT_LLM_KEY"]

# ---- App ----
app = FastAPI(title="DSA Master — SDET Edition")
api = APIRouter(prefix="/api")


def utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# ============================================================================
# Models
# ============================================================================
class SignupReq(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    name: str = Field(min_length=1, max_length=80)


class LoginReq(BaseModel):
    email: EmailStr
    password: str


class AuthResp(BaseModel):
    token: str
    user: dict


class ProgressReq(BaseModel):
    topic_slug: str
    kind: str  # 'lesson' | 'problem' | 'quiz'
    item_id: str  # lesson title / problem title / quiz question hash
    correct: Optional[bool] = None
    code: Optional[str] = None


class CodeAttemptReq(BaseModel):
    topic_slug: str
    problem_title: str
    code: str


class TutorReq(BaseModel):
    model_config = ConfigDict(extra="ignore")
    session_id: str
    message: str
    context: Optional[str] = None  # topic/problem context


# ============================================================================
# Auth
# ============================================================================
@api.post("/auth/signup", response_model=AuthResp)
async def signup(req: SignupReq):
    existing = await db.users.find_one({"email": req.email.lower()})
    if existing:
        raise HTTPException(400, "Email already registered")
    user_id = str(uuid.uuid4())
    doc = {
        "id": user_id,
        "email": req.email.lower(),
        "name": req.name,
        "password_hash": hash_password(req.password),
        "created_at": utcnow_iso(),
    }
    await db.users.insert_one(doc)
    token = create_access_token(user_id, doc["email"])
    return AuthResp(token=token, user={"id": user_id, "email": doc["email"], "name": doc["name"]})


@api.post("/auth/login", response_model=AuthResp)
async def login(req: LoginReq):
    user = await db.users.find_one({"email": req.email.lower()}, {"_id": 0})
    if not user or not verify_password(req.password, user["password_hash"]):
        raise HTTPException(401, "Invalid email or password")
    token = create_access_token(user["id"], user["email"])
    return AuthResp(token=token, user={"id": user["id"], "email": user["email"], "name": user["name"]})


@api.get("/auth/me")
async def me(current=Depends(get_current_user)):
    user = await db.users.find_one({"id": current["id"]}, {"_id": 0, "password_hash": 0})
    if not user:
        raise HTTPException(404, "User not found")
    return user


# ============================================================================
# Content
# ============================================================================
def _public_topic(t: dict) -> dict:
    """Strip solutions from problems (clients should request solution separately if needed)."""
    return {
        "slug": t["slug"],
        "title": t["title"],
        "level": t["level"],
        "order": t["order"],
        "icon": t["icon"],
        "tagline": t["tagline"],
        "lesson_count": len(t["lessons"]),
        "problem_count": len(t["problems"]),
        "quiz_count": len(t["quiz"]),
    }


@api.get("/topics")
async def list_topics():
    return [_public_topic(t) for t in sorted(TOPICS, key=lambda x: x["order"])]


@api.get("/topics/{slug}")
async def get_topic(slug: str):
    for t in TOPICS:
        if t["slug"] == slug:
            return t
    raise HTTPException(404, "Topic not found")


# ============================================================================
# Progress
# ============================================================================
@api.post("/progress")
async def save_progress(req: ProgressReq, current=Depends(get_current_user)):
    doc = {
        "id": str(uuid.uuid4()),
        "user_id": current["id"],
        "topic_slug": req.topic_slug,
        "kind": req.kind,
        "item_id": req.item_id,
        "correct": req.correct,
        "code": req.code,
        "created_at": utcnow_iso(),
    }
    # upsert: one record per (user, topic, kind, item)
    await db.progress.update_one(
        {
            "user_id": current["id"],
            "topic_slug": req.topic_slug,
            "kind": req.kind,
            "item_id": req.item_id,
        },
        {"$set": doc},
        upsert=True,
    )
    return {"ok": True}


@api.get("/progress")
async def get_progress(current=Depends(get_current_user)):
    rows = await db.progress.find({"user_id": current["id"]}, {"_id": 0}).to_list(2000)
    # also produce a per-topic summary
    by_topic: dict = {}
    for r in rows:
        slug = r["topic_slug"]
        if slug not in by_topic:
            by_topic[slug] = {"lessons": 0, "problems": 0, "quiz_correct": 0, "quiz_total": 0}
        if r["kind"] == "lesson":
            by_topic[slug]["lessons"] += 1
        elif r["kind"] == "problem":
            by_topic[slug]["problems"] += 1
        elif r["kind"] == "quiz":
            by_topic[slug]["quiz_total"] += 1
            if r.get("correct"):
                by_topic[slug]["quiz_correct"] += 1
    return {"items": rows, "summary": by_topic}


def _compute_streak(solved_dates_iso: list[str]) -> dict:
    """Compute current + longest streak from a list of ISO-date strings (YYYY-MM-DD...)."""
    if not solved_dates_iso:
        return {
            "current_streak": 0,
            "longest_streak": 0,
            "last_solved_date": None,
            "solved_today": False,
        }
    days = sorted({s[:10] for s in solved_dates_iso}, reverse=True)
    today = date.today()
    today_str = today.isoformat()
    yesterday_str = (today - timedelta(days=1)).isoformat()

    # Current streak — must include today or yesterday to remain "alive"
    current = 0
    if days[0] in (today_str, yesterday_str):
        prev = date.fromisoformat(days[0])
        current = 1
        for d in days[1:]:
            cur_d = date.fromisoformat(d)
            if (prev - cur_d).days == 1:
                current += 1
                prev = cur_d
            else:
                break

    # Longest streak across history (forward scan)
    asc = sorted({s[:10] for s in solved_dates_iso})
    longest = 1
    run = 1
    for i in range(1, len(asc)):
        if (date.fromisoformat(asc[i]) - date.fromisoformat(asc[i - 1])).days == 1:
            run += 1
            longest = max(longest, run)
        else:
            run = 1
    return {
        "current_streak": current,
        "longest_streak": longest,
        "last_solved_date": days[0],
        "solved_today": days[0] == today_str,
    }


@api.get("/streak")
async def get_streak(current=Depends(get_current_user)):
    rows = await db.progress.find(
        {"user_id": current["id"], "kind": "problem"}, {"_id": 0, "created_at": 1}
    ).to_list(5000)
    return _compute_streak([r["created_at"] for r in rows if r.get("created_at")])


@api.post("/code/save")
async def save_code(req: CodeAttemptReq, current=Depends(get_current_user)):
    doc = {
        "user_id": current["id"],
        "topic_slug": req.topic_slug,
        "problem_title": req.problem_title,
        "code": req.code,
        "updated_at": utcnow_iso(),
    }
    await db.code_attempts.update_one(
        {
            "user_id": current["id"],
            "topic_slug": req.topic_slug,
            "problem_title": req.problem_title,
        },
        {"$set": doc},
        upsert=True,
    )
    return {"ok": True}


@api.get("/code/{topic_slug}/{problem_title}")
async def load_code(topic_slug: str, problem_title: str, current=Depends(get_current_user)):
    doc = await db.code_attempts.find_one(
        {"user_id": current["id"], "topic_slug": topic_slug, "problem_title": problem_title},
        {"_id": 0},
    )
    return doc or {}


# ============================================================================
# AI Tutor (streaming SSE)
# ============================================================================
SYSTEM_PROMPT = (
    "You are DSA Master Tutor — an expert teacher of Data Structures, Algorithms, and "
    "Software-Development-Engineer-in-Test (SDET) interview preparation.\n\n"
    "Style guide:\n"
    "1. Explain in SIMPLE language, as if to a curious beginner — but never dumb things down.\n"
    "2. Use small concrete examples (real numbers / strings), not abstract symbols.\n"
    "3. When the question is about a coding problem, give HINTS first, then a step-by-step "
    "approach, then code only if explicitly asked.\n"
    "4. Always state the time and space complexity at the end of any algorithm.\n"
    "5. Tie answers back to SDET interview relevance whenever possible.\n"
    "6. Keep responses focused — 3 to 6 short paragraphs is usually enough.\n"
    "7. Format code blocks with triple backticks and a language tag."
)


@api.post("/tutor/chat")
async def tutor_chat(req: TutorReq, current=Depends(get_current_user)):
    """Stream the AI tutor reply as Server-Sent Events."""
    user_text = req.message.strip()
    if not user_text:
        raise HTTPException(400, "Empty message")

    sys_msg = SYSTEM_PROMPT
    if req.context:
        sys_msg += f"\n\nCurrent context the user is studying:\n{req.context}"

    chat = LlmChat(
        api_key=EMERGENT_LLM_KEY,
        session_id=f"{current['id']}:{req.session_id}",
        system_message=sys_msg,
    ).with_model("anthropic", "claude-sonnet-4-6")

    # Persist user message
    await db.tutor_messages.insert_one(
        {
            "user_id": current["id"],
            "session_id": req.session_id,
            "role": "user",
            "content": user_text,
            "created_at": utcnow_iso(),
        }
    )

    async def event_gen():
        collected = []
        try:
            async for ev in chat.stream_message(UserMessage(text=user_text)):
                if isinstance(ev, TextDelta):
                    collected.append(ev.content)
                    # SSE format: data: <payload>\n\n
                    yield f"data: {ev.content}\n\n"
                elif isinstance(ev, StreamDone):
                    break
        except Exception as e:
            logging.exception("Tutor stream error")
            yield f"data: [error: {str(e)}]\n\n"
        # Persist assistant reply
        full = "".join(collected)
        await db.tutor_messages.insert_one(
            {
                "user_id": current["id"],
                "session_id": req.session_id,
                "role": "assistant",
                "content": full,
                "created_at": utcnow_iso(),
            }
        )
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_gen(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@api.get("/tutor/history/{session_id}")
async def tutor_history(session_id: str, current=Depends(get_current_user)):
    rows = (
        await db.tutor_messages.find(
            {"user_id": current["id"], "session_id": session_id}, {"_id": 0}
        )
        .sort("created_at", 1)
        .to_list(500)
    )
    return rows


# ============================================================================
# Boot
# ============================================================================
@api.get("/")
async def root():
    return {"app": "DSA Master — SDET Edition", "topics": len(TOPICS)}


app.include_router(api)
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get("CORS_ORIGINS", "*").split(","),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s - %(message)s")


@app.on_event("shutdown")
async def shutdown():
    client.close()
