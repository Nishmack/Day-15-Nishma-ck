# Exercise 3 — Architecture Sketch

> Full sketch saved as `ARCHITECTURE.md` in the repo root.

## Component diagram

```
[User]
  ↓ types question in Streamlit UI
[Streamlit App]  (app.py)
  ↓ prompt-injection guard (guards.py)
  ↓ embed question
[Sentence Transformers — all-MiniLM-L6-v2]  (@st.cache_resource, loaded once)
  ↓ query embedding
[Chroma persistent collection]  (chroma_db/, pre-indexed from data/*.md)
  ↓ top 3 chunks + metadata (day, filename)
[Streamlit App]
  ↓ builds prompt with context + question
[Gemini API]  (system prompt: answer only from context, cite the day)
  ↓ answer text
[Streamlit App]
  ↓ displays answer + sources, grouped by day
```

## Indexing pipeline (runs once at startup or via separate script)

```
[data/*.md lesson files]
  → [chunker — overlapping sentence groups]
  → [embedder — SentenceTransformer]
  → [Chroma collection on disk — chroma_db/]
```

## External dependencies

| Dependency | Role | If slow or fails |
|------------|------|------------------|
| Google Gemini API | Answer generation | Show `st.error`, do not display partial answer |
| Sentence Transformers | Local embeddings | First load is slow; cache with `@st.cache_resource` |
| ChromaDB | Vector storage | Index built on disk; rebuild if collection corrupt |

## Where state lives

| State | Location |
|-------|----------|
| Source documents | `data/` on disk (committed to repo) |
| Vector index | `chroma_db/` on disk (gitignored, rebuilt locally) |
| Embedding model weights | Downloaded once, cached by Hugging Face / Streamlit cache |
| API key | `.env` file (gitignored) |
| Session Q&A history | `st.session_state` (in memory, lost on refresh) |

## ReAct loop

Not applicable — this capstone is RAG-only, not an agent.
