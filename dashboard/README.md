# Football performance dashboard

![Static summary of match ratings and model errors](summary.svg)

This static summary uses the local analysis results. The interactive Power BI report contains the three pages described below. The original report stores a data model, so it remains local.

## 01 · Overview

Start with the number of matches, players, and appearances. Compare average ratings by month, match outcome, and role. Use the league, team, and month slicers to narrow the sample before comparing team win rates.

A player can appear in many matches. The reference analysis includes 27,899 unique player IDs and 173,317 appearances. Use the appearance count when interpreting average ratings.

## 02 · Player & Team Insights

Compare outfield goal contributions, chances created, and defensive actions per 90 minutes. Check minutes played alongside the per-90 figures because short appearances can produce extreme rates. The team scatterplot compares average rating with goals per match, while the rating distribution separates goalkeepers from outfield players.

## 03 · ML Performance

Compare predictions with recorded ratings and inspect the error distribution. The [role metrics](../outputs/power_bi/model_metrics.csv) show why the overall error alone can be misleading. Use the [role-specific rankings](../outputs/power_bi/feature_importance_by_role.csv) to investigate differences in the signals the model uses.

The summary CSVs contain precomputed values. Filtering a team or month in the fact table does not recalculate those CSVs. For a filtered MAE, average the absolute error of test appearances in the current selection.

## Rebuild the report

Follow the [data preparation and relationship guide](../README.md#power-bi) and apply the [report theme](../themes/Football_Analytics_Theme.json). The CSV exports provide the data for rebuilding the visuals. They do not include report formatting, custom measures, or bookmarks.
