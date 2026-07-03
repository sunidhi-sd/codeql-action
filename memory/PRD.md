# Simple Hi App — PRD

## Original Problem Statement
A minimal web app that displays a "Hi" message. Built for quick agent testing.
- Frontend: React
- Backend: FastAPI
- Database: MongoDB (not used in flows)
- No auth, no DB interaction

## Architecture
- React frontend (CRA + Tailwind + shadcn scaffolding present but unused for this minimal page)
- FastAPI backend exposing `/api/` and `/api/health`
- MongoDB client initialized (parity with template); no collections used

## User Personas
- Emergent agent / operator validating the build pipeline

## Core Requirements
- Single centered/left-aligned "Hi" heading
- Backend health endpoint
- Clean, minimal aesthetic (no AI-slop gradients)

## Implemented (2026-02-03)
- `GET /api/` → `{"message": "Hi"}`
- `GET /api/health` → `{"status": "ok", "message": "Hi"}`
- Frontend home page with:
  - "Hi" heading (Fraunces serif, large display)
  - Live health-check indicator dot + `BACKEND CONNECTED` subtitle
  - Warm cream palette + subtle grid backdrop + entrance animation
- Test IDs: `hi-page`, `hi-heading`, `hi-subtitle`, `hi-status-dot`

## Backlog / Next
- P2: Add a tiny visitor counter using MongoDB (would exercise DB path)
- P2: Dark-mode toggle
