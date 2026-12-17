# University Starts Prediction — Machine Learning Coursework

**Module:** _[module code and title]_
**Assessment:** _[assessment name]_

## Project

An early-prediction model for university entry. Using only information available early in the admissions
cycle (before results day and clearing), the project investigates whether an applicant will actually
**start university**, and whether summing those predictions gives an accurate forecast of **how many
people will start**.

## Research Question

> **Can we predict, from application-stage data available early in the cycle, whether an applicant will
> start university, and how accurately does this forecast the total number of starters?**

## Dataset

| Field | Detail |
|---|---|
| **Name** | _[dataset name]_ |
| **Source/provider** | _[source]_ |
| **URL** | _[link]_ |
| **DOI** | _[doi, if any]_ |
| **Licence** | _[licence]_ |
| **Date accessed** | _[date]_ |
| **Academic use** | _[permitted? state the licence terms]_ |
| **Size** | _[rows]_ applicants × _[n]_ features + 1 target |

**Citation:**
_[Author (year) Title [Dataset]. Provider. URL]_

The file is stored unmodified at `data/raw/applicants.csv`.

## Target

`Started` — whether the applicant started university in the cycle (1 = started, 0 = did not start).

Task type: **binary classification**, with probabilities summed to give a cohort-level count forecast.
The primary measures are ROC-AUC, Brier score (probability quality) and the **error in the predicted
number of starters**, because a good count needs well-calibrated probabilities, not just good labels.

## Features

Candidate features are grouped by **when they become available**:

- **Application stage (used):** subject area, provider, route, region, prior attainment, demographics, etc.
- **Offer stage (used if available before the prediction date):** offer type, firm/insurance choice
- **Late stage (excluded as leakage):** results-day outcomes, clearing, confirmation status

Feature decisions, including which columns are excluded because they would not exist at the intended
prediction time (a leakage consideration), are justified in the report. The list lives in
`src/data_prep.py` (`LEAKAGE_COLS`).

## Project Structure

```
data/raw/          Original, untouched dataset (applicants.csv)
data/processed/    Processed data, if a saved copy is needed
notebooks/         EDA and modelling notebooks
src/               Reusable Python functions/scripts
report/            Report drafts and final report
README.md          This file
requirements.txt   Packages required to reproduce the work
```

## Requirements

Python 3.11+ with the packages listed in `requirements.txt`.

## How to Run

1. Clone the repository: `git clone https://github.com/<your-username>/<repo-name>.git`
2. Install requirements: `pip install -r requirements.txt`
3. Put the dataset at `data/raw/applicants.csv` and edit the column lists in `src/data_prep.py`
4. Open the notebooks in `notebooks/` and run them in numbered order, top to bottom.

## Models

Baseline (`DummyClassifier`) and candidate models (Logistic Regression, Random Forest, Gradient Boosting,
HistGradientBoosting), compared with `StratifiedKFold` cross-validation on the training set only.
**Gradient Boosting** is the focus model and is tuned with `RandomizedSearchCV`.

## Evaluation

ROC-AUC, average precision, Brier score, F1 and accuracy; calibration curve; and the **predicted vs actual
number of starters** on the held-out test set.

## Outputs

_To be completed._
