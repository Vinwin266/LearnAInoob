# Python Environment for AI Voice Agents

This workspace is now configured for:

- Rich Python hover/autocomplete/type suggestions in VS Code
- Linting + formatting + static type checks
- A starter CLI to improve vocabulary for spoken AI-agent output

## 1) One-time setup

```bash
make install
cp .env.example .env
```

Then add your OpenAI key in `.env`.

## 2) VS Code setup for hover/intellisense

1. Open this folder in VS Code.
2. Install recommended extensions when prompted:
   - `ms-python.python`
   - `ms-python.vscode-pylance`
   - `charliermarsh.ruff`
3. Select interpreter: `.venv/bin/python`.

Hover suggestions and auto-import completions are enabled via `.vscode/settings.json`.

## 3) Useful commands

```bash
make health
make check
make test
make vocab TEXT="we need to ask user for city and budget"
```

## 4) Project layout

- `src/voice_agent/`: starter package
- `src/voice_agent/cli.py`: CLI entrypoint
- `src/voice_agent/assistant.py`: model call + vocabulary rewrite helper
- `pyproject.toml`: dependencies and tooling config

## 5) Notes for voice-agent development

- Base dependencies include OpenAI SDK, retries, dotenv, and websocket/http utilities.
- Optional `voice` extras include `numpy`, `sounddevice`, and `soundfile` for audio I/O pipelines.
