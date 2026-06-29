"""Backend integration tests for DSA Master — SDET Edition."""
import os
import time
import uuid

import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "").rstrip("/")
if not BASE_URL:
    # Fallback: read frontend .env
    with open("/app/frontend/.env") as f:
        for line in f:
            if line.startswith("REACT_APP_BACKEND_URL"):
                BASE_URL = line.split("=", 1)[1].strip().rstrip("/")
                break

API = f"{BASE_URL}/api"

# ---------- fixtures ----------
@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


@pytest.fixture(scope="session")
def signup_user(session):
    """Create a brand-new user for this test run and return (email, password, token, user)."""
    email = f"e2e_test_{int(time.time())}_{uuid.uuid4().hex[:6]}@example.com"
    password = "test123456"
    name = "E2E Test"
    r = session.post(f"{API}/auth/signup", json={"email": email, "password": password, "name": name}, timeout=20)
    assert r.status_code == 200, f"signup failed: {r.status_code} {r.text}"
    data = r.json()
    assert "token" in data and "user" in data
    assert data["user"]["email"] == email.lower()
    return {"email": email, "password": password, "token": data["token"], "user": data["user"]}


@pytest.fixture(scope="session")
def auth_headers(signup_user):
    return {"Authorization": f"Bearer {signup_user['token']}", "Content-Type": "application/json"}


# ---------- Health ----------
class TestHealth:
    def test_health_root(self, session):
        r = session.get(f"{API}/", timeout=10)
        assert r.status_code == 200
        body = r.json()
        assert body.get("topics") == 14
        assert "app" in body


# ---------- Auth ----------
class TestAuth:
    def test_signup_duplicate_returns_400(self, session, signup_user):
        r = session.post(
            f"{API}/auth/signup",
            json={"email": signup_user["email"], "password": "test123456", "name": "Dup"},
            timeout=15,
        )
        assert r.status_code == 400

    def test_login_wrong_password(self, session, signup_user):
        r = session.post(
            f"{API}/auth/login",
            json={"email": signup_user["email"], "password": "wrong-pass"},
            timeout=15,
        )
        assert r.status_code == 401

    def test_login_success(self, session, signup_user):
        r = session.post(
            f"{API}/auth/login",
            json={"email": signup_user["email"], "password": signup_user["password"]},
            timeout=15,
        )
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data.get("token"), str) and len(data["token"]) > 10

    def test_me_without_token(self, session):
        r = session.get(f"{API}/auth/me", timeout=10)
        assert r.status_code == 401

    def test_me_with_token(self, session, signup_user, auth_headers):
        r = requests.get(f"{API}/auth/me", headers=auth_headers, timeout=10)
        assert r.status_code == 200
        body = r.json()
        assert body["email"] == signup_user["email"].lower()
        assert "password_hash" not in body


# ---------- Content ----------
class TestContent:
    def test_topics_list(self, session):
        r = session.get(f"{API}/topics", timeout=10)
        assert r.status_code == 200
        topics = r.json()
        assert isinstance(topics, list)
        assert len(topics) == 14
        # sorted by order
        orders = [t["order"] for t in topics]
        assert orders == sorted(orders)
        sample = topics[0]
        for k in ("slug", "title", "level", "order", "lesson_count", "problem_count", "quiz_count"):
            assert k in sample

    def test_topic_detail_arrays(self, session):
        r = session.get(f"{API}/topics/arrays", timeout=10)
        assert r.status_code == 200
        topic = r.json()
        assert topic["slug"] == "arrays"
        assert isinstance(topic.get("lessons"), list) and len(topic["lessons"]) > 0
        assert isinstance(topic.get("problems"), list) and len(topic["problems"]) > 0
        assert isinstance(topic.get("quiz"), list) and len(topic["quiz"]) > 0

    def test_topic_404(self, session):
        r = session.get(f"{API}/topics/nonexistent-xyz", timeout=10)
        assert r.status_code == 404


# ---------- Progress ----------
class TestProgress:
    def test_save_and_get_progress(self, auth_headers):
        payload = {"topic_slug": "arrays", "kind": "lesson", "item_id": "What is an Array?"}
        r = requests.post(f"{API}/progress", json=payload, headers=auth_headers, timeout=10)
        assert r.status_code == 200
        assert r.json().get("ok") is True

        # Submitting again should upsert (not duplicate)
        r2 = requests.post(f"{API}/progress", json=payload, headers=auth_headers, timeout=10)
        assert r2.status_code == 200

        r3 = requests.get(f"{API}/progress", headers=auth_headers, timeout=10)
        assert r3.status_code == 200
        body = r3.json()
        assert "items" in body and "summary" in body
        matches = [
            i for i in body["items"]
            if i["topic_slug"] == "arrays" and i["kind"] == "lesson" and i["item_id"] == "What is an Array?"
        ]
        assert len(matches) == 1, f"expected upsert, got {len(matches)}"
        assert body["summary"].get("arrays", {}).get("lessons", 0) >= 1


# ---------- Code save/load ----------
class TestCode:
    def test_save_and_load_code(self, auth_headers):
        r = requests.post(
            f"{API}/code/save",
            json={"topic_slug": "arrays", "problem_title": "Two Sum", "code": "def two_sum(): pass"},
            headers=auth_headers,
            timeout=10,
        )
        assert r.status_code == 200
        assert r.json().get("ok") is True

        r2 = requests.get(f"{API}/code/arrays/Two%20Sum", headers=auth_headers, timeout=10)
        assert r2.status_code == 200
        body = r2.json()
        assert body.get("code") == "def two_sum(): pass"
        assert body.get("problem_title") == "Two Sum"


# ---------- AI Tutor SSE ----------
class TestTutor:
    SESSION_ID = f"sess_{uuid.uuid4().hex[:8]}"

    def test_tutor_chat_streaming(self, signup_user):
        headers = {
            "Authorization": f"Bearer {signup_user['token']}",
            "Content-Type": "application/json",
            "Accept": "text/event-stream",
        }
        payload = {"session_id": self.SESSION_ID, "message": "Explain Big-O briefly"}
        with requests.post(f"{API}/tutor/chat", json=payload, headers=headers, stream=True, timeout=60) as r:
            assert r.status_code == 200, f"tutor returned {r.status_code}: {r.text[:300]}"
            assert "text/event-stream" in r.headers.get("content-type", "")
            data_lines = 0
            collected = []
            t0 = time.time()
            for raw in r.iter_lines(decode_unicode=True):
                if raw is None:
                    continue
                if raw.startswith("data:"):
                    data_lines += 1
                    collected.append(raw)
                    if "[DONE]" in raw:
                        break
                if time.time() - t0 > 45:
                    break
            assert data_lines >= 1, f"no SSE data lines received; got: {collected[:3]}"

    def test_tutor_history(self, auth_headers):
        # Use the same session id; history should contain at least user+assistant messages from prior test.
        # Allow up to ~5s buffer for assistant message persistence.
        time.sleep(2)
        r = requests.get(f"{API}/tutor/history/{self.SESSION_ID}", headers=auth_headers, timeout=15)
        assert r.status_code == 200
        rows = r.json()
        assert isinstance(rows, list)
        # at least the user message should be persisted
        roles = [m.get("role") for m in rows]
        assert "user" in roles, f"no user message in history; rows={rows}"
