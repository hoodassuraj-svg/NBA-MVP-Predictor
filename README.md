# NBA-MVP-Predictor

This project predicts NBA MVP odds, then shows them in a simple web page.

## What this does

- Trains on historical MVP-style seasons in `data/historical_mvp_features.csv`
- Pulls **live** player season stats from balldontlie
- Pulls **live** MVP news headlines if `NEWS_API_KEY` is set
- Pulls **live** X/Twitter posts if `TWITTER_BEARER_TOKEN` is set
- Produces `mvp_probability` for each player
- Builds an HTML dashboard so you can actually view the odds

## Fastest way to use it (copy/paste)

### 1) Install dependencies
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Set API keys
```bash
export BALLDONTLIE_API_KEY="be744e79-398a-42fb-9cf7-2aeb847f3794"
export NEWS_API_KEY="<optional-news-api-key>"
export TWITTER_BEARER_TOKEN="<optional-x-bearer-token>"
```

### 3) Generate predictions
```bash
PYTHONPATH=src python -m nba_mvp_predictor.cli predict --season 2024 --output output/mvp_predictions.csv
```

### 4) Generate the dashboard page
```bash
PYTHONPATH=src python -m nba_mvp_predictor.cli dashboard --predictions output/mvp_predictions.csv --output output/dashboard.html
```

### 5) Open the app in browser
```bash
python -m http.server 8000
```
Open: `http://localhost:8000/output/dashboard.html`

## Is this live data?

- **Live now:** box-score season averages from balldontlie
- **Live if key provided:** NewsAPI headlines
- **Live if key provided:** X/Twitter recent MVP posts

## Cost / credits (simple answer)

- Your code/repo is free.
- API providers can charge money if you go over free tier limits.
- So there is no separate fee inside this repo itself, but external APIs may have costs.

## How to push this to GitHub (very simple)

You do this in terminal from this repo folder.

### Step 1) Create an empty repo on GitHub
- On GitHub, click **New repository**.
- Name it (example: `NBA-MVP-Predictor`).
- Do **not** add README/license/gitignore there (keep it empty).
- Click **Create repository**.

### Step 2) Connect your local repo to GitHub
Copy your repo URL from GitHub, then run:

```bash
git remote -v
git remote add origin <your-github-repo-url>   # only run this if origin does not exist
```

If `origin` already exists and is wrong, fix it with:

```bash
git remote set-url origin <your-github-repo-url>
```

### Step 3) Push your branch

```bash
git branch --show-current
git push -u origin <your-branch-name>
```

### Step 4) Put it on main (optional)
If your default branch is `main` and you want your latest branch merged:

```bash
git checkout main
git merge <your-branch-name>
git push origin main
```

That’s it — files are uploaded to GitHub automatically. No copy/paste in the web UI.

## Make commands

```bash
make help
make predict
make dashboard
make serve
```

## How to test

```bash
python -m compileall src
PYTHONPATH=src python -m nba_mvp_predictor.cli --help
PYTHONPATH=src python -m nba_mvp_predictor.cli predict --help
PYTHONPATH=src python -m nba_mvp_predictor.cli dashboard --help
```
