# Exercise 2 — One-Page Spec

> Deliverable saved as `SPEC.md` in the repo root.

## What it does

A web app where AI Engineering interns can ask natural-language questions about course material and get answers grounded in the actual lesson content, with citations pointing to which day's material the answer came from. The user types a question, waits briefly while the app retrieves relevant passages, and reads an answer followed by source excerpts grouped by day. If the answer is not in the course material, the app says so clearly instead of guessing.

## Who it's for

Interns in the Techgebra AI Engineering Internship cohort who want a faster way to find information than searching through 13+ markdown lesson files manually. It is also for me as the builder — I will use it to review earlier topics while working on later capstone days.

## How it works

1. All daily lesson markdown files in `data/` are loaded and chunked with overlapping sentence groups.
2. Chunks are embedded with `all-MiniLM-L6-v2` and stored in a persistent Chroma collection, tagged with metadata for day number and source filename.
3. A user types a question into a Streamlit interface.
4. The question is embedded and matched against the closest chunks (top 3).
5. Gemini generates an answer using only the retrieved context and a strict system prompt.
6. The answer is shown with citations indicating which day(s) and passages it drew from.
7. Prompt-injection attempts are blocked before any retrieval or generation runs.

## Out of scope

- No support for file formats other than markdown
- No user accounts or saved conversation history across sessions
- No editing of lesson content through the app
- No PDF upload or dynamic document upload in v1 — course markdown in `data/` only
- Not optimised for documents outside the course material domain
- No agent tools or web search — retrieval-only Q&A
