#!/usr/bin/env bash
set -eo pipefail

COLOR_GREEN=`tput setaf 2;`
COLOR_BLUE=`tput setaf 4;`
COLOR_RED=`tput setaf 1;`
COLOR_NC=`tput sgr0;` # No Color

echo "${COLOR_BLUE}Running black formatter${COLOR_NC}"
if uv run black .; then
    echo "OK"
else
    echo "${COLOR_RED}Black formatting failed${COLOR_NC}"
    exit 1
fi

echo "${COLOR_BLUE}Running ruff linter and formatter${COLOR_NC}"
if uv run ruff check --fix .; then
    echo "OK"
else
    echo "${COLOR_RED}Ruff linting issues found${COLOR_NC}"
    exit 1
fi

echo "${COLOR_BLUE}Starting mypy${COLOR_NC}"
if uv run mypy {{cookiecutter.app_name}}; then
    echo "OK"
else
    echo "${COLOR_RED}MyPy type checking issues found${COLOR_NC}"
    exit 1
fi

echo "${COLOR_BLUE}Sorting pyproject.toml${COLOR_NC}"
if uv run toml-sort pyproject.toml --all --in-place; then
    echo "OK"
else
    echo "${COLOR_RED}TOML sorting failed${COLOR_NC}"
    exit 1
fi

echo "${COLOR_GREEN}All checks passed successfully!${COLOR_NC}"