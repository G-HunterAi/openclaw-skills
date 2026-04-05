# Data Analysis Skill

Turn raw data into decisions with statistical rigor and awareness of common pitfalls. Provides methodology-first approach to data analysis with guardrails against analytical mistakes.

## Features

- **Statistical hypothesis testing**: Compare groups rigorously
- **Cohort analysis**: Track user behavior over time
- **Regression analysis**: Predict outcomes and find drivers
- **Segmentation**: Discover natural groups in data
- **Anomaly detection**: Find unusual patterns
- **Time series analysis**: Understand trends and seasonality
- **Pitfall detection**: Catch common analytical mistakes
- **Decision-focused methodology**: Analysis supports real decisions

## When to Use

- Comparing groups (A/B tests, cohorts, segments)
- Finding what predicts outcomes
- Understanding user behavior over time
- Identifying trends and patterns
- Making data-driven decisions
- Detecting unusual activity

## When NOT to Use

- Simple data transformations (→ use spreadsheets)
- Data pipeline engineering (→ use dbt, Airflow)
- ML model training (→ use scikit-learn, TensorFlow)
- Visualization only (→ use BI tools like Tableau)

## Requirements

- Python 3.10+
- pandas, numpy, scipy, matplotlib
- Optional: scikit-learn, statsmodels

## Installation

```bash
pip install pandas numpy scipy matplotlib
# Optional: seaborn scikit-learn statsmodels jupyter
```

## Quick Start

### Load Data
```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df.head())
print(df.describe())
```

### Compare Two Groups
```python
from scipy import stats

group_a = df[df['group'] == 'A']['metric']
group_b = df[df['group'] == 'B']['metric']

t_stat, p_value = stats.ttest_ind(group_a, group_b)
print(f"p-value: {p_value:.4f}")  # < 0.05 = significant
```

### Retention Cohort Analysis
```python
retention = pd.pivot_table(
    df,
    values='user_id',
    index='signup_week',
    columns='days_since_signup',
    aggfunc='count'
)

# Normalize to percentages
retention_pct = retention.div(retention.iloc[:, 0], axis=0) * 100
```

### Predict with Regression
```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)

print(f"Accuracy: {model.score(X_test, y_test):.3f}")
```

## Core Principles

### Analysis Without a Decision is Just Arithmetic
Always clarify: **What would change if this shows X vs Y?**

### Methodology First
1. **What decision** does this support?
2. **What would change your mind?**
3. **What data** do you have vs need?
4. **What timeframe** matters?

### Statistical Rigor Checklist
- Sample size sufficient?
- Comparison groups equivalent?
- Multiple comparisons controlled?
- Effect size meaningful?
- Uncertainty quantified?
- Confounders controlled?

## Common Pitfalls to Avoid

| Pitfall | Fix |
|---------|-----|
| Simpson's Paradox | Always segment; check if trend reverses |
| Survivorship Bias | Include churned; don't just analyze "survivors" |
| Comparing Unequal Periods | Normalize per-day or use YoY |
| p-Hacking | Pre-register hypotheses; report all tests |
| Spurious Correlation | Detrend data; check if controlling for time removes relationship |
| Averaging Percentages | Recalculate from totals, never average directly |
| Selection Bias | Randomize; verify groups are balanced pre-test |
| Confusing Causation | Need experiment, natural experiment, or controls |

See `references/pitfalls.md` for detailed examples.

## Analysis Techniques

| Question | Technique |
|----------|-----------|
| "Is X different from Y?" | Hypothesis test |
| "What predicts Z?" | Regression |
| "How do users behave over time?" | Cohort analysis |
| "Are these groups different?" | Segmentation |
| "What's unusual?" | Anomaly detection |
| "What are the trends?" | Time series analysis |

See `references/techniques.md` for implementation details.

## Output Standards

1. **Lead with insight**, not methodology
2. **Quantify uncertainty** (ranges, not point estimates)
3. **State limitations** (what analysis can't tell you)
4. **Recommend next steps** (what strengthens conclusion)

## Works Well With

- **in-depth-research**: Add data-driven answers to research
- **postgres-advanced**: Query complex databases for analysis
- **web-scraper**: Collect data to analyze
- **workflow-orchestrator**: Schedule recurring analyses

## Example Scenarios

### A/B Test Evaluation
Compare conversion rates between control and treatment groups with proper statistical testing.

### Churn Prediction
Identify high-risk customers using classification models.

### Retention Cohort Analysis
Compare retention curves across signup cohorts to evaluate product changes.

### Segmentation
Discover natural user segments using clustering.

### Market Basket Analysis
Find which products are purchased together.

## License

MIT - See LICENSE file for details
