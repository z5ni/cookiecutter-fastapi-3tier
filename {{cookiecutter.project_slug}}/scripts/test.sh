#!/usr/bin/env bash
set -eo pipefail

COLOR_GREEN=`tput setaf 2;`
COLOR_BLUE=`tput setaf 4;`
COLOR_NC=`tput sgr0;` # No Color

echo "${COLOR_BLUE}Starting black${COLOR_NC}"
uv run black .
echo "OK"

echo "${COLOR_BLUE}Starting ruff${COLOR_NC}"
uv run ruff check --fix .
echo "OK"

echo "${COLOR_BLUE}Starting mypy${COLOR_NC}"
uv run mypy {{cookiecutter.app_name}}
echo "OK"

echo "${COLOR_BLUE}Sort pyproject.toml${COLOR_NC}"
uv run toml-sort pyproject.toml --all --in-place
echo "OK"

echo "${COLOR_BLUE}Starting pytest with coverage${COLOR_NC}"
uv run coverage run -m pytest --asyncio-mode=auto
uv run coverage report -m
uv run coverage html

echo "${COLOR_GREEN}All tests passed successfully!${COLOR_NC}"