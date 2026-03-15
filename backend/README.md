# Backend Phase 1 Skeleton

This directory is created for Phase 1 task alignment.

## Module Skeleton

- `src/api/`: API layer (routes/contracts)
- `src/models/`: persistence models
- `src/services/`: business services

## Environment Strategy

Use `.env.example` as the template and create a local `.env` file for real values.

- Keep secrets only in local `.env`.
- Keep defaults in `.env.example` for team onboarding.
- Runtime should read environment variables only; do not hardcode credentials.

