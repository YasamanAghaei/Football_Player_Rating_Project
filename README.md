# Football Player Rating Analysis

How closely can match statistics reproduce a football player's recorded rating? This project studies **173,317 player performances across 6,818 matches**. It follows each observation from the raw CSV through quality checks, exploratory analysis, regression modeling, and Power BI reporting.

The initial model missed the recorded rating by **0.216 points on average** on later matches. That average hides a substantial difference between roles. Mean absolute error was **0.185 for outfield players** and **0.620 for goalkeepers**. The modeling notebook investigates this gap by comparing feature availability and testing a separate goalkeeper model.

[Results](#results) · [Notebook guide](#notebook-guide) · [Run locally](#run-locally) · [Power BI](#power-bi) · [Data and licensing](#data-and-licensing)

![Portfolio summary showing mean ratings by match result and test errors by player role](dashboard/summary.svg)

[Explore the three Power BI report pages](dashboard/README.md) · [Compare models](outputs/model_comparison.csv) · [Inspect the tuning results](outputs/tuning_results.csv)

## What the model measures

Each row represents one player in one match. The target, `player_rating`, is the numerical rating recorded in the source dataset. Inputs include events from that same match, such as goals, completed actions, and the team result.

This is a **post-match analysis**. A coach or analyst can use it to explore which recorded statistics help explain ratings and where the model makes larger errors. The inputs become available during or after play, so the evaluation cannot establish pre-match forecasting ability. A close fit to the recorded rating also does not establish that the rating captures every aspect of player performance.

## Results

The following figures come from the saved local analysis. The training period covers January 31 through May 10, 2025 (137,772 rows). The test period covers May 11 through June 8, 2025 (35,545 rows).

| Histogram-based gradient boosting model | MAE ↓ | RMSE ↓ | R² ↑ |
| --- | ---: | ---: | ---: |
| Initial | 0.21555 | 0.35368 | 0.80265 |
| Tuned | 0.21536 | 0.35359 | 0.80275 |

Mean absolute error (MAE) measures the average absolute difference in rating points. Root mean squared error (RMSE) gives larger misses more weight. R² measures the fraction of variation explained relative to predicting the test-set mean.

Tuning reduced MAE by about 0.00019 points. The larger practical finding comes from breaking down the initial model's errors by role.

| Player group | Test rows | MAE | RMSE | R² |
| --- | ---: | ---: | ---: | ---: |
| Outfield players | 33,039 | 0.1849 | 0.2972 | 0.8516 |
| Goalkeepers | 2,506 | 0.6198 | 0.7809 | 0.4678 |

Goalkeepers account for about 7% of test rows. Their average error is more than three times the outfield error. The source columns lack goalkeeper-specific measures such as saves and shots faced. Adding those measures would be a useful experiment, although the current results cannot establish how much they would help.

[View the test metrics by role](outputs/power_bi/model_metrics.csv)

### How do ratings differ by match result?

Players on winning teams averaged 7.18 points, compared with 6.80 in draws and 6.38 in losses. Each appearance carries the same weight in these averages. The distributions overlap, so the team result alone leaves substantial variation between players.

![Distribution of player ratings for wins, draws, and losses](docs/figures/rating-by-result.png)

### Which features mattered most?

![Permutation importance for the initial model. Goal contributions and team result lead, followed by chances created, duel win rate, and touches.](docs/importance.png)

The notebook shuffles one test feature at a time and measures how much the initial model's MAE increases over five repetitions. Shuffling goal contributions increased MAE by about 0.160 rating points. Shuffling team result increased it by about 0.152.

These values describe the model's reliance on each feature. They cannot tell us how many rating points a player earns for a goal. Related features, such as goals and total goal contributions, can also share predictive information.

The rankings also vary by role. Goal contributions ranked first for outfield players. For goalkeepers, team result ranked first and touches ranked second.

[Overall feature rankings](outputs/power_bi/feature_importance_overall.csv) · [Rankings by role](outputs/power_bi/feature_importance_by_role.csv)

## Notebook guide

Run each notebook from top to bottom in its own kernel. The links also let readers inspect the analysis and retained charts without installing Python.

| Step | Questions and methods | Local results |
| --- | --- | --- |
| [01 · Data understanding and cleaning](notebooks/data_understanding_cleaning_01.ipynb) | Are there duplicate rows, invalid dates, impossible rates, or conflicting team and goal records? Check missingness by role and league, standardize text and dates, and compare rates with counts. | Clean CSV and a separate file of flagged rows |
| [02 · Exploratory data analysis](notebooks/exploratory_data_analysis_02.ipynb) | How do ratings vary with match result, home advantage, minutes played, and player role? Which statistics correlate with ratings? | Inline charts and summaries |
| [03 · Feature engineering and modeling](notebooks/feature_engineering_modeling_03.ipynb) | How well do models generalize to later games? Compare a mean baseline and boosted trees, tune parameters, inspect residuals, evaluate goalkeepers, and calculate permutation importance. | Trained pipeline, evaluation tables, and Power BI exports |

### Data quality and coverage

The reference CSV contains 173,587 rows and 63 columns. The cleaning notebook separates 270 rows with contradictory team or goal information for review. It retains unusual but plausible performances and preserves missing values for later preprocessing. A missing statistic and a recorded zero can have different meanings.

The cleaned data covers 27,899 distinct player IDs, 1,342 team IDs, and 201 league IDs. These counts describe the available sample. Results may change for other competitions, seasons, or rating providers.

### Modeling decisions

1. **Construct features.** Combine goals and assists, normalize passing volume to 90 minutes, and calculate the share of duels won.
2. **Split on match dates.** Find the date where cumulative row count reaches 80%. Put that date and all later dates in the test set. Check match IDs for overlap. The same player may appear on both sides.
3. **Fit preprocessing on training data.** Impute numerical values with medians and categorical values with the most frequent category. One-hot encode categorical features.
4. **Compare and tune.** Use a training-mean baseline and a `HistGradientBoostingRegressor`. Run randomized search using MAE across three expanding training windows, each followed by a later validation period.
5. **Examine errors.** Compare actual and predicted ratings, inspect residuals by role, and compare general and goalkeeper-specific models on aligned validation dates.

## Run locally

Use Python 3.10 or newer. The source dataset is **not included**. You can read the notebooks and inspect the charts without it. Reproducing the calculations requires a compatible CSV.

### 1. Prepare the input

Place the UTF-8, comma-separated source file at `data/raw/football_player_rating_dataset.csv`. The [header template](docs/input-columns.csv) lists all 63 expected column names and contains no player records.

| Column group | Examples |
| --- | --- |
| Match and competition | `match_id`, `match_date`, `league_id`, `home_score`, `away_score` |
| Player and team | `player_id`, `team_id`, `is_goalkeeper`, `is_home_team` |
| Target and exposure | `player_rating`, `minutes_played` |
| Attacking and passing | `goals`, `assists`, `chances_created`, `total_passes` |
| Defending and possession | `tackles_won`, `recoveries`, `duels_won`, `duels_lost` |

### 2. Create an environment

From the project root on macOS or Linux, run

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell, run

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Check the CSV and start Jupyter

```bash
python scripts/check_data.py
python -m pip install -r requirements.txt
python -m jupyter lab
```

The checker uses only the Python standard library. It checks required headers, duplicate column names, row widths, and the presence of data. The first notebook checks the meaning and consistency of the values.

Open the notebooks in the order above and select the virtual environment kernel. Alternatively, open the project folder in VS Code and use its Jupyter extension. Run from the project root or the notebooks directory so relative paths resolve correctly.

The notebooks create output directories automatically. Rerunning them can overwrite generated files. Exact scores can vary with the input data and library versions.

## Generated files

Five aggregate CSVs are included for review. Running notebook 03 refreshes them. The row-level exports and trained pipeline stay local.

| Local path | Contents |
| --- | --- |
| `data/processed/football_clean.csv` | Input to notebooks 02 and 03 |
| `data/quality/football_quality_issues.csv` | Rows set aside with quality flags |
| `outputs/model_comparison.csv` | Initial and tuned model test scores |
| `outputs/tuning_results.csv` | Hyperparameter search results |
| `outputs/models/hgb_tuned_model.joblib` | Tuned preprocessing and regression pipeline |
| `outputs/power_bi/` | Nine CSV tables for reporting |

## Power BI

After running notebook 03, import the CSVs from `outputs/power_bi/` into Power BI Desktop. Use `fact_player_match.csv` as the central table. Create one-to-many relationships from each dimension to the fact table using the matching key.

| Dimension | Shared key |
| --- | --- |
| `dim_date.csv` | `date_key` |
| `dim_match.csv` | `match_id` |
| `dim_player.csv` | `player_id` |
| `dim_team.csv` | `team_id` |
| `dim_league.csv` | `league_id` |

Use `model_metrics.csv`, `feature_importance_overall.csv`, and `feature_importance_by_role.csv` as summary tables. Import the [Football Analytics theme](themes/Football_Analytics_Theme.json) from the report's **View → Themes** menu.

For an error comparison, filter the fact table to `model_split = Test`, group by `player_role`, and average `absolute_error`. The overall value should be about 0.21555 for the reference data. Predictions are blank on training rows by design.

**The dashboard predictions and metrics use the initial model.** The saved Joblib pipeline contains the tuned model. The notebook generates CSVs only. The local Power BI report file is excluded because it may contain embedded data.

## Data and licensing

The original dataset provider, download link, and redistribution terms remain unverified. The raw and processed data, quality report, trained model, and binary Power BI reports are excluded through [the ignore rules](.gitignore). The repository includes aggregate results and selected notebook charts. Confirm permission to share these materials and add the original dataset citation before public release.

No code license has been selected. The project owner should choose one if they intend to grant reuse rights.
