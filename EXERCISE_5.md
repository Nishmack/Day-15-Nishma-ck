# Exercise 5 — Final Check Before Tomorrow

Re-read SPEC.md and answer honestly:

## Can I realistically build this core pipeline in one day (Day 16)?

**Yes.** I already built the same pipeline on Day 11 (chunking, Chroma indexing, retrieval, Gemini generation, citations) and deployed it on Day 14. Day 16 is adapting that code to read multiple markdown files from `data/` with day metadata — not inventing a new architecture.

## Can I realistically add a usable interface in one day (Day 17)?

**Yes.** The Streamlit UI pattern is proven from Day 9 and Day 14: question input, answer display, source citations below, spinner during indexing. Day 17 is polish (layout, history, error states), not a new UI framework.

## Is anything in "what it does" more ambitious than it needs to be?

**Trimmed already.** The spec explicitly excludes PDF upload, user accounts, cross-session history, and agent tools. v1 is fixed markdown in `data/` only — the same scope as Day 14's single-file app, extended to multiple lesson files.

## Scope I will not add during build week

- PDF or dynamic file upload → note for post-capstone backlog
- Multi-turn memory beyond current session → out of scope
- Agent / web search layer → out of scope

---

## Check Your Understanding

### 1. Why is writing a spec before coding considered higher leverage than the same hour spent writing code?

A spec forces deliberate scope and design decisions upfront. Without it, code makes those decisions for you — often poorly and one feature at a time — which leads to rework and scope creep. One hour clarifying *what* to build and *what not* to build saves many hours of debugging the wrong thing.

### 2. What's the difference between the spec's "how it works" and the architecture sketch?

The spec's **how it works** is a user-facing, plain-English walkthrough of the pipeline (what happens from question to answer). The **architecture sketch** is a technical map: named components, data flow between them, where state lives, external dependencies, and failure handling — the blueprint for implementation.

### 3. Why does a spec need an explicit "out of scope" section?

Naming what you are *not* building prevents accidental scope creep under time pressure. On Day 17, when debugging the UI, it is tempting to add "just one more feature" — the out-of-scope list is a commitment you made when thinking clearly, before the pressure hit.

### 4. Your architecture sketch shows the embedding model being loaded fresh on every user question. Is that a problem? What would you check from Day 9?

Yes — reloading the model on every question would be slow and wasteful. From Day 9 (Streamlit), use `@st.cache_resource` so the SentenceTransformer is loaded once per server session and reused for every query.

### 5. You're tempted to add "and it should also support PDF uploads" to your spec right now. What should you do with that idea instead of adding it immediately?

Write it down as a post-v1 backlog item (as in this spec's out-of-scope list), not as in-scope work. Ship the focused markdown-only RAG first; add PDF support only after the core pipeline is working and deployed.
