# VED AI Dashboard

Upload a CSV and analyze it with Claude (claude-sonnet-4-6).

## Run locally

```bash
pip install flask
ANTHROPIC_API_KEY=sk-ant-xxx python3 server.py
# Open http://localhost:3000
```

Without an API key the app starts in demo mode — the UI loads but CSV analysis won't work.

## Deploy to Vercel

1. Push this folder to a GitHub repo.
2. Import the repo in [vercel.com](https://vercel.com).
3. Add `ANTHROPIC_API_KEY` in **Project Settings → Environment Variables**.
4. Deploy — Vercel uses `api/analyze.js` as the serverless endpoint automatically.

## Project structure

```
vscode-ved/
├── index.html      # Frontend UI
├── server.py       # Local Flask dev server
├── api/
│   └── analyze.js  # Vercel serverless function (Anthropic proxy)
├── vercel.json     # Vercel routing config
└── README.md
```
