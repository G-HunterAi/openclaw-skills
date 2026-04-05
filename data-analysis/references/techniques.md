# Analysis Techniques — When to Use Each

Reference guide for choosing and implementing the right analytical technique.

## Hypothesis Testing

**Use when:** Comparing two or more groups to determine if a difference is real or random chance.

### Technique Selection

| Data type | Groups | Test | When |
|-----------|--------|------|------|
| Continuous | 2 | t-test (if normal) or Mann-Whitney | Compare means of two groups |
| Continuous | 3+ | ANOVA or Kruskal-Wallis | Compare means of 3+ groups |
| Proportions | 2 | Chi-square or Fisher's exact | Compare percentages between groups |
| Paired data | 2 | Paired t-test or Wilcoxon signed-rank | Before/after, matched pairs |

### Implementation

```python
from scipy import stats

# Two-group t-test
t_stat, p_value = stats.ttest_ind(group_a, group_b)

# Interpretation:
# p-value < 0.05: Difference is statistically significant
# p-value > 0.05: Could be random variation

# Calculate effect size (Cohen's d)
mean_diff = group_a.mean() - group_b.mean()
pooled_std = ((len(group_a)-1)*group_a.std() + (len(group_b)-1)*group_b.std()) / (len(group_a)+len(group_b)-2)
cohens_d = mean_diff / pooled_std
```

### Key outputs
- **p-value**: Probability of seeing this difference by chance
- **Effect size**: How big is the difference? (Cohen's d, odds ratio)
- **Confidence interval**: Range of plausible true values (95% CI)

### Watch out for
- Large samples make everything "significant" — always check effect size
- Multiple comparisons inflate false positives (use Bonferroni correction)
- Normality assumptions (use non-parametric tests if violated)
- The difference might be statistically significant but not practically meaningful

---

## Cohort Analysis

**Use when:** Understanding how user behavior changes over time, segmented by when they started.

### Types of Cohort Analysis

- **Retention cohorts**: % of users still active N days after signup
- **Revenue cohorts**: Revenue per cohort over time
- **Behavioral cohorts**: Feature adoption by signup cohort

### Implementation

```python
import pandas as pd

# Build retention matrix: cohort × days_since_signup
retention = pd.pivot_table(
    df,
    values='user_id',
    index='signup_week',  # Cohort
    columns='days_since_signup',  # Time period
    aggfunc='count'
)

# Normalize: convert to % retained
retention_pct = retention.div(retention.iloc[:, 0], axis=0) * 100

# Visualize
import matplotlib.pyplot as plt
retention_pct.plot(figsize=(12, 6))
plt.ylabel('% Retained')
plt.show()
```

### What to look for

- **Declining cohorts**: New cohorts retaining better or worse?
- **Shape of curve**: How fast do users drop off?
- **Stabilization**: Do curves flatten (users who stick around)?

### Watch out for

- **Cohort size differences**: Small cohorts = noisy data
- **Seasonality**: December cohort behaves differently than June
- **Definition consistency**: What counts as "active"? Login? Purchase? View?

---

## Funnel Analysis

**Use when:** Understanding conversion through a multi-step process.

### Implementation

```python
# Define stages and count users at each
stages = ['visited', 'signup', 'activated', 'purchased']

funnel = []
for stage in stages:
    count = (df['stage'] == stage).sum()
    funnel.append(count)

# Calculate conversion rates
conversion_rates = [funnel[i+1] / funnel[i] for i in range(len(funnel)-1)]

# Visualize
import matplotlib.pyplot as plt
plt.bar(stages, funnel)
plt.ylabel('Users')
plt.title('Conversion Funnel')
plt.show()

# Find biggest drop-off
max_drop_idx = conversion_rates.index(min(conversion_rates))
print(f"Biggest drop-off: {stages[max_drop_idx]} → {stages[max_drop_idx+1]}")
```

### Key outputs

- **Conversion rates per stage**: Where do we lose users?
- **Biggest drop-off points**: Investigate these
- **Segment comparison**: Do mobile/desktop/new/returning have different funnels?

### Watch out for

- **Time window**: Did they convert eventually, or just not today?
- **Stage ordering**: Users don't always follow linear paths (use multi-path analysis for complex flows)
- **Definition of "same session"**: vs "ever" matters for interpretation

---

## Regression Analysis

**Use when:** Understanding what predicts an outcome, controlling for other factors.

### Types of Regression

- **Linear**: Continuous outcome (revenue, time spent)
- **Logistic**: Binary outcome (churned/retained, converted/didn't)
- **Poisson**: Count outcome (purchases, logins)

### Implementation

```python
from sklearn.linear_model import LinearRegression, LogisticRegression

# Linear regression: predict continuous value
model = LinearRegression()
model.fit(X, y)
print(f"R²: {model.score(X, y):.3f}")  # Variance explained
print(f"Coefficients: {model.coef_}")   # Effect of each variable

# Logistic regression: predict binary outcome
model = LogisticRegression()
model.fit(X, y_binary)
y_pred_proba = model.predict_proba(X)[:, 1]  # Probability of positive class
```

### Key outputs

- **Coefficients**: Effect of each variable, holding others constant
- **R²**: How much variance is explained (0-1; higher is better)
- **p-values per variable**: Statistical significance
- **Residual plots**: Are assumptions met?

### Interpretation

```
Coefficient = 0.5 means:
  - 1-unit increase in X → 0.5-unit increase in Y (linear)
  - 1-unit increase in X → 65% increase in odds of positive outcome (logistic)
```

### Watch out for

- **Multicollinearity**: Correlated predictors (high VIF)
- **Omitted variable bias**: Missing important controls
- **Extrapolation**: Don't predict far outside data range
- **Causation**: Observational data can't prove causation

---

## Segmentation/Clustering

**Use when:** Discovering natural groups in your data.

### Techniques

- **K-means**: Simple, fast, assumes spherical clusters
- **Hierarchical**: Shows cluster relationships, good for exploration
- **RFM**: Business-specific (Recency, Frequency, Monetary)

### Implementation

```python
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Prepare data: normalize features
X_scaled = StandardScaler().fit_transform(X)

# Find clusters
kmeans = KMeans(n_clusters=3, random_state=42)
clusters = kmeans.fit_predict(X_scaled)

# Profile each cluster
for cluster_id in range(3):
    mask = clusters == cluster_id
    print(f"\nCluster {cluster_id} (n={mask.sum()}):")
    print(X[mask].mean())
```

### Choosing Number of Clusters

```python
# Elbow method: inertia vs number of clusters
inertias = []
for k in range(1, 8):
    kmeans = KMeans(n_clusters=k)
    kmeans.fit(X_scaled)
    inertias.append(kmeans.inertia_)

# Look for "elbow" in curve where inertia stops decreasing rapidly
plt.plot(range(1, 8), inertias)
plt.xlabel('Number of Clusters')
plt.ylabel('Inertia')
plt.show()
```

### Key outputs

- **Cluster profiles**: Average values per segment
- **Segment sizes**: How many users in each?
- **Distinguishing characteristics**: What makes each segment unique?

### Watch out for

- **Garbage in, garbage out**: Feature selection matters heavily
- **Cluster count is subjective**: Elbow method gives guidance, not truth
- **Stability**: Do clusters hold with different random seeds?

---

## Anomaly Detection

**Use when:** Finding unusual data points that warrant investigation.

### Approaches

**Statistical**
```python
import numpy as np

mean = df['metric'].mean()
std = df['metric'].std()

# Beyond 2-3 standard deviations
anomalies = df[np.abs(df['metric'] - mean) > 3 * std]
```

**IQR Method** (more robust to outliers)
```python
Q1 = df['metric'].quantile(0.25)
Q3 = df['metric'].quantile(0.75)
IQR = Q3 - Q1

# Beyond 1.5*IQR
anomalies = df[(df['metric'] < Q1 - 1.5*IQR) | (df['metric'] > Q3 + 1.5*IQR)]
```

**Domain Rules** (business logic)
```python
# Negative revenue is impossible
anomalies = df[df['revenue'] < 0]

# Future dates shouldn't exist
anomalies = df[df['date'] > pd.Timestamp.now()]
```

### Key outputs

- **Flagged records**: Which are anomalies?
- **Anomaly score**: How far from normal?
- **Context**: Why is this unusual?

### Watch out for

- **Seasonality**: Black Friday isn't an anomaly (high is normal)
- **Trends**: Growth makes old "normal" look like anomalies
- **False positives**: Investigate before acting

---

## Time Series Analysis

**Use when:** Understanding patterns in data over time.

### Components of Time Series

- **Trend**: Long-term direction (up or down)
- **Seasonality**: Repeating patterns (daily, weekly, yearly)
- **Noise**: Random variation

### Implementation

```python
import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose

# Decompose: separate trend, seasonal, residual
ts = df.set_index('date')['metric']
decomposition = seasonal_decompose(ts, period=365)  # Annual seasonality

decomposition.plot()
plt.tight_layout()
plt.show()

# Year-over-year comparison (removes seasonality)
df['last_year'] = df['metric'].shift(365)
df['yoy_change_pct'] = (df['metric'] / df['last_year'] - 1) * 100
```

### Key outputs

- **Trend direction and strength**: Is it growing? How fast?
- **Seasonal patterns identified**: Weekly? Monthly? Yearly?
- **Forecast with uncertainty**: What's coming?

### Watch out for

- **Comparing different lengths**: January (31 days) vs February (28 days)
- **Holidays/events**: One-time vs recurring events
- **Structural breaks**: COVID, product changes, external shocks affect patterns

---

## Technique Selection by Question

| Question | Technique | Output |
|----------|-----------|--------|
| "Is X different from Y?" | Hypothesis test | p-value + effect size + CI |
| "What predicts Z?" | Regression | Coefficients + R² + residual check |
| "How do users behave over time?" | Cohort analysis | Retention curves by cohort |
| "Are these groups different?" | Segmentation | Profiles + statistical comparison |
| "What's unusual?" | Anomaly detection | Flagged points + context |
| "What are trends?" | Time series | Trend + seasonality + forecast |
| "Where do we lose users?" | Funnel analysis | Drop-off rates by stage |

---

## General Guidelines

1. **Start simple**: Descriptive statistics before complex models
2. **Visualize first**: Plot the data before formal analysis
3. **Check assumptions**: Different tests have different requirements
4. **Report uncertainty**: Confidence intervals, not just point estimates
5. **Consider effect size**: Statistical significance ≠ practical importance
6. **Validate results**: Can you replicate on different data? Different time period?
