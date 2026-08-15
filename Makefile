PYTHON = python3
VENV = venv
PIP = $(VENV)/bin/pip
PY = $(VENV)/bin/python

run: install
	$(PY) fly-in.py

install:
	@test -d $(VENV) || $(PYTHON) -m venv $(VENV)
	@$(PIP) install --upgrade pip > /dev/null
	@$(PIP) install flake8 mypy pygame > /dev/null

clean:
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@find . -type d -name ".mypy_cache" -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete
	@clear
	@echo "\033[32mEvery cleanup!!"

fclean:
	@find . -type d -name "__pycache__" -exec rm -rf {} +
	@find . -type d -name ".mypy_cache" -exec rm -rf {} +
	@find . -type f -name "*.pyc" -delete
	@rm -rf venv
	@clear
	@echo "\033[32mProject full cleanup!!"

debug: install
	$(PY) -m pdb fly-in.py

lint: install
	$(VENV)/bin/flake8 .
	$(VENV)/bin/mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: install
	$(VENV)/bin/flake8 .
	$(VENV)/bin/mypy . --strict

help:
	@echo "\033[35mAvailable Make commands:\033[0m"
	@echo ""
	@echo "\033[33minstall\033[0m      Install project dependencies."
	@echo "\033[33mrun\033[0m          Execute the main script project (e.g., via Python interpreter)."
	@echo "\033[33mdebug\033[0m        Run the main script in debug mode using Python’s built-in debugger (e.g., pdb)."
	@echo "\033[33mclean\033[0m        Remove temporary files or caches (e.g., __pycache__, .mypy_cache) to keep the project environment clean."
	@echo "\033[33mfclean\033[0m       Remove all temporary files, caches, output directory and also delete the virtual environment."
	@echo "\033[33mlint\033[0m         Execute flake8 . and mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs"
	@echo "\033[33mlint-strict\033[0m  Execute flake8 . and mypy . --strict"

.DEFAULT:
	@echo "\033[31mError: Unknown command.\033[0m"
	@echo "Use \033[33mmake help\033[0m to see all available commands."

.PHONY: install run debug clean fclean lint lint-strict .DEFAULT help
