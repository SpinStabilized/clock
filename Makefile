# Makefile for Clock.app
PYTHON = python

ifeq ($(VIRTUAL_ENV),)
	ADD_PIPENV := pipenv run
else
	ADD_PIPENV :=
endif

.PHONY = help setupdev clean run dist-test dist

.DEFAULT_GOAL = help

setup-dev: ## Setup a pipenv for the source and install dependencies
	@echo "Checking for pipenv"
ifeq (, $(shell which pipenv))
	$(error "pipenv command not found")
else
	@echo "Setting up pipenv"
	PYTHON_CONFIGURE_OPTS="--enable-framework" pipenv --python 3.9
	pipenv install
endif

clean: ## Remove the build/ and dist/ directories
	if [ -d "build" ]; then rm -rf build; fi
	if [ -d "dist" ]; then rm -rf dist; fi

run: ## Run the clock app from the python source
	$(ADD_PIPENV) ${PYTHON} Clock.py

run-dist-test: dist-test ## Build and run the dist-test built app
	./dist/Clock.app/Contents/MacOS/Clock

run-dist: dist ## Build and run the full application
	open dist/Clock.app

dist-test: clean ## Build a test application bundle in dist/ that links to source modules
	$(ADD_PIPENV) python setup.py py2app -A

dist: clean ## Build a full app package in dist/
	$(ADD_PIPENV) python setup.py py2app

uninstall: clean ## Remove build/ and dist/ directories and uninstall virtualenv
	pipenv --rm

help: ## Show this help
	@egrep -h '\s##\s' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'
