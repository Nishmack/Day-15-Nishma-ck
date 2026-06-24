# Exercise 1 — Decide and Justify

## Capstone choice

**RAG app**

## Use case

A web-based Q&A tool for the Techgebra AI Engineering Internship cohort that answers questions about course material — for example, an intern can ask *"what did we cover on chunking?"* or *"how does the ReAct loop work?"* and get an answer grounded in the actual lesson content, with citations pointing to which day's material the answer came from.

## Why this over the other two

**Over a chatbot:** A generic conversational assistant would need a strong persona and multi-turn memory to stand out, but my real need is faster access to factual course content. RAG directly solves that problem and lets me demonstrate retrieval quality, citations, and evaluation — skills I want to show employers.

**Over an agent:** I built a working ReAct agent on Days 10–11, but a real tool-using agent adds more moving parts (tool selection, failure modes, overscoping) than I can polish in four days. A focused RAG app lets me ship something complete: indexed course docs, a Streamlit UI, guardrails, evaluation, and deployment — all building on my Day 11 and Day 14 work.
