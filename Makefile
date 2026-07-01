SHELL := /bin/bash

.PHONY: init up down logs open validate pull-models

init:
	@test -f .env || cp .env.example .env
	@mkdir -p data/langflow
	@echo "Initialized .env and data/langflow"

up: init
	docker compose up -d langflow
	@echo "Langflow: http://127.0.0.1:$${LANGFLOW_HOST_PORT:-7861}"

logs:
	docker compose logs -f langflow

down:
	docker compose down

open:
	xdg-open http://127.0.0.1:$${LANGFLOW_HOST_PORT:-7861}

pull-models:
	ollama pull bge-m3:567m
	ollama pull qwen2.5:7b

validate:
	python3 scripts/validate_project.py
