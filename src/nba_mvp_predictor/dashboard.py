from __future__ import annotations

from pathlib import Path

import pandas as pd


def build_dashboard_html(predictions_csv: str | Path, output_html: str | Path = "output/dashboard.html") -> Path:
    """Generate a lightweight HTML dashboard from MVP prediction output."""
    df = pd.read_csv(predictions_csv).sort_values("mvp_probability", ascending=False).head(15)
    df["odds_pct"] = (df["mvp_probability"] * 100).round(2)

    rows = "\n".join(
        f"<tr><td>{idx+1}</td><td>{row['player']}</td><td>{row.get('gp', '—')}</td><td>{row['odds_pct']}%</td></tr>"
        for idx, (_, row) in enumerate(df.iterrows())
    )

    leader = df.iloc[0]
    html = f"""<!doctype html>
<html>
<head>
  <meta charset='utf-8'>
  <title>NBA MVP Odds Dashboard</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; background:#0b1020; color:#e8ecff; }}
    .card {{ background:#141b34; border-radius:12px; padding:20px; margin-bottom:18px; }}
    h1, h2 {{ margin:0 0 12px 0; }}
    table {{ width:100%; border-collapse:collapse; }}
    th, td {{ padding:10px; border-bottom:1px solid #2b355f; text-align:left; }}
    .leader {{ font-size:1.1rem; color:#8ad7ff; }}
  </style>
</head>
<body>
  <h1>NBA MVP Predictor</h1>
  <div class='card'>
    <h2>Current favorite</h2>
    <div class='leader'>{leader['player']} — {leader['odds_pct']}% MVP probability</div>
  </div>
  <div class='card'>
    <h2>Top candidates</h2>
    <table>
      <thead><tr><th>Rank</th><th>Player</th><th>Games</th><th>MVP Odds</th></tr></thead>
      <tbody>
      {rows}
      </tbody>
    </table>
  </div>
</body>
</html>
"""

    out = Path(output_html)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out
