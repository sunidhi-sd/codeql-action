# DSA Master — SDET Edition · PRD

## Problem statement (original)
> Create a simple web app where dsa can be teach properly. Should be for beginner to pro level. should be able to practice in the same. should be able to teach in simple way to understand for sdet interview preparation

## User choices captured
- Content scope: Full coverage (Core DSA + SDET + System design basics)
- Practice modes: MCQ + in-browser code editor + AI hints
- AI tutor: Yes (Claude Sonnet 4.6 via Emergent LLM Key, streaming SSE)
- Accounts: JWT email/password with progress tracking
- Design: Agent-chosen — Swiss & High-Contrast (light theme, dark code-editor pane)

## User personas
- **SDET candidate** (primary): needs short lessons, frequent practice, AI explanations.
- **CS student / career-switcher**: needs beginner ladder before tackling pro problems.

## Architecture
- **Backend**: FastAPI + MongoDB (Motor). Routes prefixed `/api`. JWT (PyJWT) + bcrypt. AI tutor via `emergentintegrations` (LlmChat → Claude Sonnet 4.6) streamed over SSE.
- **Frontend**: React 19 + react-router 7, Tailwind + Shadcn UI customized to Swiss aesthetic, Sonner for toasts, custom markdown renderer for lesson/tutor content.
- **Auth**: `Authorization: Bearer <token>` header; token in `localStorage.dsa_token`.

## Implemented (Feb 2026)
- [2026-02] Landing page (hero + Tetris feature grid + topic ladder + final CTA)
- [2026-02] Signup / Login pages with JWT
- [2026-02] Dashboard with stats (lessons done, problems solved, quiz accuracy) and topic ladder
- [2026-02] Topic detail with Lessons / Practice / Quiz tabs
- [2026-02] Problem page with split-pane (problem · dark editor), hint, solution reveal, autosave, mark-solved
- [2026-02] AI Tutor: floating panel (Sheet) + full /tutor page with persistent history, streaming Claude responses
- [2026-02] 14 topics across Beginner / Intermediate / Pro, 32 coding problems, 25+ MCQs
- [2026-02] Company tags on 25+ problems (Amazon, Google, Facebook, Microsoft, Apple, Adobe, LinkedIn, Bloomberg, Uber, Atlassian, Goldman Sachs)
- [2026-02] Bug fix: AI Tutor floating button repositioned to bottom-left to avoid Emergent badge collision

## Backlog
### P0 — for production polish
- Live code execution sandbox (right now `Run` button is a no-op + toast). Pyodide or judge0 integration.
- Email verification + password reset

### P1 — engagement
- Daily streak / spaced-repetition queue
- Topic-level progress percentage on dashboard cards (already shows %, needs better polish)
- Share solved-problem cards on Twitter/LinkedIn (growth loop)

### P2 — content
- Add more topics: Tries, Bit manipulation, Heaps, Union-Find
- System design micro-lessons specifically for SDETs (load testing, fixture services)
- Interview mock mode: timed quiz pulling from random topics

## Endpoints (current)
- POST /api/auth/signup, POST /api/auth/login, GET /api/auth/me
- GET /api/topics, GET /api/topics/{slug}
- POST /api/progress, GET /api/progress
- POST /api/code/save, GET /api/code/{slug}/{title}
- POST /api/tutor/chat (SSE), GET /api/tutor/history/{session_id}

## Test credentials
- See `/app/memory/test_credentials.md`
