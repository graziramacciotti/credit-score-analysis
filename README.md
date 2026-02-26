# Credit Score Analysis

Exploratory data analysis and predictive modeling on simulated credit scores from the [Credit Score API](https://github.com/graziramacciotti/credit-score-api).

Part of the [Credit Score Ecosystem](https://github.com/graziramacciotti) ->  a set of four connected projects demonstrating a complete data workflow.

> *Note: Variable names and API responses are in Portuguese as this project simulates the Brazilian credit scoring context.*

## About

This project generates 500+ synthetic financial profiles, collects their credit scores from the API, and then explores which factors have the most impact on scoring. A regression model is trained to reverse-engineer the API's scoring formula.

## Ecosystem

| Project | Description |
|---------|-------------|
| [Credit Score API](https://github.com/graziramacciotti/credit-score-api) | REST API with scoring logic |
| **Credit Score Analysis** (this) | EDA and predictive modeling |
| [Credit Score ETL](https://github.com/graziramacciotti/credit-score-etl) | Batch pipeline with SQLite |
| [Credit Score Dashboard](https://github.com/graziramacciotti/credit-score-dashboard) | Interactive Streamlit dashboard |

## Project Structure

```
credit-score-analysis/
├── data/                           # Generated datasets
├── notebooks/
│   ├── 01_data_collection.ipynb    # Generate profiles + collect scores
│   ├── 02_eda.ipynb                # Exploratory data analysis
│   └── 03_modeling.ipynb           # Predictive modeling + feature importance
├── src/
│   ├── api_client.py               # API wrapper with retry logic
│   ├── profile_generator.py        # Synthetic profile generation
│   ├── collect_data.py             # CLI data collection script
│   └── utils.py                    # Shared visualization helpers
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

```bash
git clone https://github.com/graziramacciotti/credit-score-analysis.git
cd credit-score-analysis
python -m venv venv
.\venv\Scripts\activate 
pip install -r requirements.txt
```

## Usage

**Prerequisites:** The Credit Score API must be running on `http://localhost:8000`.

```bash
# Option 1: Run notebooks interactively
jupyter notebook notebooks/

# Option 2: Collect data via CLI
python src/collect_data.py --count 500
```

Run notebooks in order: 01 → 02 → 03.

## Key Findings

TBD

## Tech Stack

Python, Pandas, NumPy, Matplotlib, Scikit-learn, Faker, Jupyter

## Author

Grazi Ramacciotti 
- [LinkedIn](https://linkedin.com/in/graziramacciotti)
- [GitHub](https://github.com/graziramacciotti)
