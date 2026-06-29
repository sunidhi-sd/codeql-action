"""Streak feature tests for GET /api/streak and POST /api/progress integration."""
import os
import time
import uuid
from datetime import date

import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "").rstrip("/")
if not BASE_URL:
    with open("/app/frontend/.env") as f:
        for line in f:
            if line.startswith("REACT_APP_BACKEND_URL"):
                BASE_URL = line.split("=", 1)[1].strip().rstrip("/")
                break
API = f"{BASE_URL}/api"


@pytest.fixture(scope="module")
def fresh_user():
    """Brand-new user with zero progress."""
    email = f"streak_test_{int(time.time())}_{uuid.uuid4().hex[:6]}@example.com"
    password = "test123456"
    r = requests.post(
        f"{API}/auth/signup",
        json={"email": email, "password": password, "name": "Streak Test"},
        timeout=20,
    )
    assert r.status_code == 200, f"signup failed: {r.status_code} {r.text}"
    data = r.json()
    return {"email": email, "token": data["token"], "user": data["user"]}


@pytest.fixture(scope="module")
def headers(fresh_user):
    return {
        "Authorization": f"Bearer {fresh_user['token']}",
        "Content-Type": "application/json",
    }


# ---------- Streak tests ----------
class TestStreak:
    def test_streak_unauthenticated_returns_401(self):
        r = requests.get(f"{API}/streak", timeout=10)
        assert r.status_code == 401, f"expected 401, got {r.status_code}: {r.text}"

    def test_streak_zero_for_fresh_user(self, headers):
        r = requests.get(f"{API}/streak", headers=headers, timeout=10)
        assert r.status_code == 200
        body = r.json()
        assert body["current_streak"] == 0
        assert body["longest_streak"] == 0
        assert body["last_solved_date"] is None
        assert body["solved_today"] is False

    def test_streak_one_after_first_problem(self, headers):
        # Save a problem progress
        r = requests.post(
            f"{API}/progress",
            json={
                "topic_slug": "arrays",
                "kind": "problem",
                "item_id": "Two Sum",
            },
            headers=headers,
            timeout=10,
        )
        assert r.status_code == 200
        assert r.json().get("ok") is True

        # GET streak
        r2 = requests.get(f"{API}/streak", headers=headers, timeout=10)
        assert r2.status_code == 200
        body = r2.json()
        today_str = date.today().isoformat()
        assert body["current_streak"] == 1, f"expected 1, got {body}"
        assert body["longest_streak"] == 1, f"expected 1, got {body}"
        assert body["solved_today"] is True
        assert body["last_solved_date"] == today_str

    def test_streak_idempotent_on_same_problem(self, headers):
        # Post the same problem again
        r = requests.post(
            f"{API}/progress",
            json={
                "topic_slug": "arrays",
                "kind": "problem",
                "item_id": "Two Sum",
            },
            headers=headers,
            timeout=10,
        )
        assert r.status_code == 200

        r2 = requests.get(f"{API}/streak", headers=headers, timeout=10)
        body = r2.json()
        assert body["current_streak"] == 1, f"expected idempotent 1, got {body}"
        assert body["longest_streak"] == 1

    def test_streak_does_not_multiply_with_multiple_problems_same_day(self, headers):
        # Post a different problem the same day
        r = requests.post(
            f"{API}/progress",
            json={
                "topic_slug": "arrays",
                "kind": "problem",
                "item_id": "Maximum Subarray (Kadane)",
            },
            headers=headers,
            timeout=10,
        )
        assert r.status_code == 200

        r2 = requests.get(f"{API}/streak", headers=headers, timeout=10)
        body = r2.json()
        assert body["current_streak"] == 1, f"expected 1 (multiple problems same day), got {body}"
        assert body["longest_streak"] == 1
        assert body["solved_today"] is True
