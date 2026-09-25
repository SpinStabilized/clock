# Makefile for Clock.app

setup-dev: ## Create the .venv and install dependencies with uv
	@echo "Checking for uv"
ifeq (, $(shell which uv))
	$(error "uv command not found, see https://docs.astral.sh/uv/")
else
	uv sync
endif

clean: ## Remove the build/ and dist/ directories
	rm -rf build dist
.PHONY: clean

run: ## Run the clock app from the python source
	uv run python Clock.py
.PHONY: run

run-dist-test: dist-test ## Build and run the dist-test built app
	./dist/Clock.app/Contents/MacOS/Clock
.PHONY: run-dist-test

run-dist: dist ## Build and run the full application
	open dist/Clock.app
.PHONY: run-dist

dist-test: clean ## Build a test application bundle in dist/ that links to source modules
	uv run python setup.py py2app -A
.PHONY: dist-test

dist: clean ## Build a full app package in dist/
	uv run python setup.py py2app
.PHONY: dist

uninstall: clean ## Remove build/ and dist/ directories and the .venv
	rm -rf .venv
.PHONY: uninstall

help: ## Show this help
	@egrep -h '\s##\s' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'
.PHONY: help
.DEFAULT_GOAL := help