# Autonomous Code Reviewer 🤖📄

A full-stack AI-powered code review system that analyzes pull requests, comments with suggestions, detects security issues, and integrates with GitHub using webhooks.

## Features

- GitHub webhook listener for PRs
- LLM-based analysis of diffs and full files
- Suggestion generation using OpenAI/GPT
- Language support: Python, JS, Go (extensible)
- Prioritizes security, performance, style
- Web dashboard to monitor and simulate reviews

## Tech Stack

- FastAPI backend
- SQLite + SQLAlchemy
- GPT-4 / Claude / LLaMA plugins
- GitHub API integration
- React.js dashboard
