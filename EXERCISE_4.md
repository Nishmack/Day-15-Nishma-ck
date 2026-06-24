# Exercise 4 — Initialise Capstone Repo

## Repo structure

```
Day15/
├── .env                 ← local secrets (gitignored)
├── .env.example         ← template for setup
├── .gitignore
├── requirements.txt
├── SPEC.md
├── README.md
├── app.py
├── data/                ← source lesson markdown (add files on Day 16)
├── ARCHITECTURE.md
├── EXERCISE_1.md … EXERCISE_5.md
```

## .gitignore

Standard course entries — `.env`, `__pycache__/`, `chroma_db/`, virtual env folders.

Verified: `.env` is ignored (`git check-ignore -v .env` → matched by `.gitignore:1:.env`).

## Skeleton README.md

Sections marked `[Coming soon]` for How it works and Setup — filled in on polish day.

## Initial commit

```bash
git init
git add .
git commit -m "Initialise capstone repo with spec and README skeleton"
```

Note: `.env` is never staged; only `.env.example` is committed.

## Verify

```powershell
git log --oneline
ls
python -m streamlit run app.py
```

Use `python -m streamlit` on Windows when `streamlit` is not on PATH.
