### HumAPI 
Human-Friendly APIs from the Command Line

## Why HumAPI?

APIs run the modern world — every app, every integration, every platform.
But they are not human-friendly:

You must memorize URLs like /users/{id}/repos.

You juggle curl flags, tokens, headers, and query params.

Docs are fragmented, tools are verbose.

HumAPI fixes this:
It lets you speak to APIs in natural language, and it handles the rest.
Think: curl + LLMs + developer ergonomics = HumAPI

### Features

Natural Language Queries
Just type:

humapi query "list my github repos"


→ HumAPI translates into an API call and prints results.

Pluggable Parser

Uses OpenAI GPT-4o-mini
 if you provide an API key.

Falls back to built-in rules if no key is set.

Multi-Service Support (MVP)

GitHub (user info, repos).

httpbin (testing, echo).

Config Management

humapi connect → store API token.

humapi config-show → view masked token.

humapi disconnect → clear config.

Safe: atomic writes + corruption backup.

Production-Ready Core

Retries on network errors + 5xx.

Timeouts and backoff logic.

Logs (with masked tokens).

Pretty-printed JSON and rich tables.

Clean Packaging

pip install git+https://github.com/Sourodiptto/humapi-core.git.

Works out of the box, no extra setup.

Quick Start
1. Install
pip install git+https://github.com/Sourodiptto/humapi-core.git

2. Connect with Token
humapi connect


Paste your GitHub Personal Access Token (PAT), or

Paste any string for httpbin demo mode.

3. Run Queries
humapi query "get my github user"
humapi query "list my github repos"
humapi query "echo hello world"

4. Manage Config
humapi config-show
humapi disconnect

📖 Commands Overview
Command	Description
humapi connect	Store your API token securely
humapi query	Run a natural language API query
humapi config-show	Show masked token + config info
humapi disconnect	Delete stored token
humapi --version	Show HumAPI version
humapi --help	See available commands
Roadmap

 CLI with colors, error handling

 Parser with LLM + fallback

 Config with atomic writes + backup

 Query engine with retries + logging

 GitHub Actions CI + pytest tests

 Add Slack, Notion, Google Sheets plugins

 Publish to PyPI (pip install humapi)

 Interactive mode (humapi shell)

 Web dashboard (multi-user)

Contributing

Contributions are welcome! 🎉

1. Fork & Clone
git clone https://github.com/<your-username>/humapi-core.git
cd humapi-core

2. Create a Virtualenv
python -m venv venv
.\venv\Scripts\Activate.ps1   # Windows
source venv/bin/activate      # Linux/Mac

3. Install Dev Requirements
pip install -r requirements.txt
pip install -e .

4. Run Tests
pytest -q

5. Lint (with ruff)
ruff check humapi

6. Open a PR

Use clear commit messages.

Write or update tests for new features.

Update README/docs if needed.

🛡️ Security

Tokens are masked in logs.

Config is stored locally in ~/.humapi/config.json with atomic writes.

Never share your config file or logs with real tokens.

## License

MIT License — free to use, hack, and improve.

## Acknowledgements

Click
 for CLI.

Requests
 for HTTP.

Rich
 for pretty output.

OpenAI
 for LLM parser support.
