# === Aircraft Pitch Model Configuration ===
SHELL := /bin/bash

# === Colors ===
GREEN  := \033[32m
BLUE   := \033[34m
YELLOW := \033[33m
RED    := \033[31m
NC     := \033[0m

.SILENT:

##@ General

.PHONY: help
help: ## Display this help message
	@echo -e "$(BLUE)Aircraft Pitch Makefile$(NC)"
	@echo ""
	@awk 'BEGIN {FS = ":.*##"; printf "Usage:\n  make $(GREEN)<target>$(NC)\n"} /^[a-zA-Z_0-9\/-]+:.*?##/ { printf "  $(GREEN)%-25s$(NC) %s\n", $$1, $$2 } /^##@/ { printf "\n$(BLUE)%s$(NC)\n", substr($$0, 5) } ' $(MAKEFILE_LIST)
	@echo ""

##@ Build & Run

.PHONY: build
build: env install run-continuous run-discrete ## Setup environment, install dependencies, and run both models

.PHONY: env
env: ## Create a Python virtual environment if it doesn't exist
	@if [ ! -d ".venv" ]; then \
		echo -e "$(BLUE)>> Creating Python virtual environment...$(NC)"; \
		python3 -m venv .venv; \
		echo -e "$(GREEN)>> Virtual environment created.$(NC)"; \
	else \
		echo -e "$(YELLOW)>> Virtual environment already exists.$(NC)"; \
	fi

.PHONY: install
install: ## Install dependencies statically from requirements.txt
	@echo -e "$(BLUE)>> Checking dependencies...$(NC)"
	@.venv/bin/pip install -r requirements.txt | grep -v 'Requirement already satisfied' || true
	@echo -e "$(GREEN)>> Dependencies installed/verified.$(NC)"

.PHONY: run-continuous
run-continuous: ## Simulate the continuous-time model (open loop)
	@echo -e "$(BLUE)>> Running the continuous-time aircraft pitch model...$(NC)"
	@.venv/bin/python src/continuous.py

.PHONY: run-discrete
run-discrete: ## Simulate the discrete-time model (open loop, ZOH)
	@echo -e "$(BLUE)>> Running the discrete-time aircraft pitch model...$(NC)"
	@.venv/bin/python src/discrete.py

##@ Clean

.PHONY: clean
clean: ## Remove virtual environment, plots, and temporary files
	@echo -e "$(YELLOW)>> Cleaning aircraft pitch files...$(NC)"
	@rm -rf .venv output
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@echo -e "$(GREEN)>> Clean complete.$(NC)"
