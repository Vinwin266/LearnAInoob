PYTHON ?= python3
VENV ?= .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
RUFF := $(VENV)/bin/ruff
MYPY := $(VENV)/bin/mypy
PYTEST := $(VENV)/bin/pytest

.PHONY: venv install check test health vocab

venv:
	$(PYTHON) -m venv $(VENV)

install: venv
	$(PIP) install --upgrade pip
	$(PIP) install -e ".[dev,voice]"

check:
	$(RUFF) check .
	$(MYPY) src

test:
	$(PYTEST)

health:
	$(PY) -m voice_agent health

vocab:
	@if [ -z "$(TEXT)" ]; then echo 'Usage: make vocab TEXT="your sentence"'; exit 1; fi
	$(PY) -m voice_agent vocab "$(TEXT)"
