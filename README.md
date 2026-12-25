# Football Player Rating Analysis

An end-to-end analysis of football player match performances, covering data quality, exploratory analysis, feature engineering, rating prediction, and preparation of Power BI dashboard data.

## Project Workflow

Run the notebooks in order:

1. `notebooks/data_understanding_cleaning_01.ipynb` inspects the raw data, checks data quality, and writes cleaned data and quality issues.
2. `notebooks/exploratory_data_analysis_02.ipynb` explores player ratings and match-performance patterns.
3. `notebooks/feature_engineering_modeling_03.ipynb` engineers features, compares and tunes regression models, evaluates feature importance, and prepares Power BI exports.

## Repository Layout

```text
data/
  raw/          Place the source CSV here; raw data is not tracked by Git
  processed/    Generated cleaned data; not tracked by Git
  quality/      Generated data-quality report; not tracked by Git
notebooks/      Analysis and modeling notebooks
outputs/
  figures/      Generated plots; not tracked by Git
  models/       Generated model files; not tracked by Git
  power_bi/     Generated dashboard exports; not tracked by Git
themes/         Power BI report theme
```

## Setup

Use Python 3.10 or newer, create and activate a virtual environment, then install the project dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate` instead of the `source` command.

Open the project folder in VS Code, select the virtual environment as the notebook kernel, and run the notebooks in the order listed above. The notebooks expect the source file at:

```text
data/raw/football_player_rating_dataset.csv
```

The notebooks create their required output directories as they run.

## Data and Licensing

The raw dataset and derived data files are excluded from Git because of their size and because their redistribution terms have not been established here. Obtain the source dataset from its provider and verify that its license permits the intended use and redistribution before publishing. Document the source and license here once confirmed. Do not commit data that you do not have permission to share.

## Outputs

Running the notebooks generates cleaned data, quality reports, plots, a tuned model, evaluation tables, and Power BI dimension/fact tables. Generated files are ignored by Git by default; keep large or licensed artifacts in local storage or distribute them through an approved data/artifact channel.

The Power BI theme is available at `themes/Football_Analytics_Theme.json`.