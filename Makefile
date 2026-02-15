PYTHON ?= python
SEASON ?= 2024
PREDICTIONS ?= output/mvp_predictions.csv
DASHBOARD ?= output/dashboard.html

.PHONY: help setup predict dashboard serve clean

help:
	@echo "NBA MVP Predictor commands"
	@echo "  make setup      - create venv and install dependencies"
	@echo "  make predict    - run MVP prediction pipeline"
	@echo "  make dashboard  - generate HTML dashboard from prediction CSV"
	@echo "  make serve      - host project at http://localhost:8000"
	@echo "  make clean      - remove generated output"

setup:
	$(PYTHON) -m venv .venv
	. .venv/bin/activate && pip install -r requirements.txt

predict:
	PYTHONPATH=src $(PYTHON) -m nba_mvp_predictor.cli predict --season $(SEASON) --output $(PREDICTIONS)

dashboard:
	PYTHONPATH=src $(PYTHON) -m nba_mvp_predictor.cli dashboard --predictions $(PREDICTIONS) --output $(DASHBOARD)

serve:
	$(PYTHON) -m http.server 8000

clean:
	$(PYTHON) -c "from pathlib import Path; [p.unlink() for p in (Path('output/mvp_predictions.csv'), Path('output/dashboard.html')) if p.exists()]"
