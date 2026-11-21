# House Price Prediction

End-to-end regression pipeline predicting California median house values with EDA, feature engineering, and ensemble models.

## Project Architecture

```text
house-price-prediction-ml/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** California Housing Dataset
- **Source:** scikit-learn `fetch_california_housing` (1990 California Census, 20,640 block groups)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Rows:** `20640`
- **N Cols:** `9`
- **Missing Values:** `0`
- **Target Mean:** `2.0685581690891475`
- **Target Std:** `1.1539561587441385`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `HistGradientBoosting`

| Model | rmse | mae | r2 |
|---|---:|---:|---:|
| Ridge | 0.7456 | 0.5332 | 0.5758 |
| RandomForest | 0.5052 | 0.3276 | 0.8053 |
| HistGradientBoosting | 0.4654 | 0.3111 | 0.8347 |

## Visualizations

### Actual Vs Predicted
![actual_vs_predicted](reports/figures/actual_vs_predicted.png)

### Eda Correlation Heatmap
![eda_correlation_heatmap](reports/figures/eda_correlation_heatmap.png)

### Eda Target Distribution
![eda_target_distribution](reports/figures/eda_target_distribution.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/house-price-prediction-ml.git
cd house-price-prediction-ml
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Data reflects 1990 California census block groups and does not capture modern market inflation.
- Median house values are capped at $500,001 in the source dataset, introducing right-censoring.

## Future Improvements

- Incorporate spatial K-Nearest Neighbors or geospatial distance features to major metro centers.
- Add SHAP explainability and hyperparameter tuning via Optuna.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-01`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
