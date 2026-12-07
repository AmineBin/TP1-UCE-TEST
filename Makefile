PYTHON ?= python

.PHONY: test unit_test perf_test coverage lint doc

test:
	$(PYTHON) -m pytest

unit_test:
	$(PYTHON) -m pytest -m "not perf"

perf_test:
	$(PYTHON) -m pytest -m perf

coverage:
	$(PYTHON) -m coverage run --source=app,binary,triangulator -m pytest
	$(PYTHON) -m coverage report -m

lint:
	$(PYTHON) -m ruff check .

doc:
	$(PYTHON) -m pdoc --html --force --output-dir docs app binary triangulator
