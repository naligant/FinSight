.PHONY: help install up down logs test lint dbt-build api app tf-plan

help:
	@echo "Targets: install, up, down, logs, test, lint, dbt-build, api, app, tf-plan"

install:
	python3 -m pip install -e ".[dev]"

.env:
	cp .env.example .env

up: .env
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

test:
	pytest

lint:
	ruff check .
	mypy

dbt-build:
	cd transform && DBT_PROFILES_DIR=. dbt build --target duckdb

api:
	uvicorn serving.main:app --reload --port 8000

app:
	streamlit run app/streamlit_app.py

tf-plan:
	terraform -chdir=infra init
	terraform -chdir=infra plan -var-file=environments/dev.tfvars
