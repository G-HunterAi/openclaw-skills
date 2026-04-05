# Analytical Pitfalls — Detailed Examples

Reference guide for the most common mistakes in data analysis.

## Simpson's Paradox

**What it is:** A trend that appears in aggregated data reverses when you segment by a key variable.

**Example:**
- Overall: Treatment A has 80% success, Treatment B has 85% → "B is better"
- But segmented by severity:
  - Mild cases: A=90%, B=85% → A is better
  - Severe cases: A=70%, B=65% → A is better
- Paradox: A is better in BOTH groups, but B looks better overall because B got more mild cases

**Why it happens**: The confounding variable (case severity) is unevenly distributed between groups.

**How to catch**:
- Always segment by obvious confounders (user type, time period, source, severity) before concluding
- If aggregate finding surprises you, segment immediately
- Ask: "Could this be driven by composition rather than true difference?"

**Real-world example**: Female students have higher rejection rates at UC Berkeley overall, but get higher acceptance rates in each individual department. Reason: more women applied to competitive departments.

---

## Survivorship Bias

**What it is:** Drawing conclusions only from "survivors" while ignoring those who dropped out.

**Example:**
- "Users who completed onboarding have 80% retention!"
- Problem: You're only looking at users who already demonstrated commitment by completing onboarding
- The 60% who abandoned onboarding aren't in your "user" dataset
- They might have abandoned because onboarding is bad

**How to catch**:
- Ask: "Who is NOT in this dataset that should be?"
- Include churned users, failed attempts, non-converters
- Compare: "Of all people who started onboarding, what % retained?"

**Real-world example**: Stock market folklore says "Stocks always go up in the long run" — ignoring companies that went bankrupt.

---

## Comparing Unequal Periods

**What it is:** Comparing metrics across time periods of different lengths or characteristics.

**Examples:**
- February (28 days) vs January (31 days) revenue — Feb looks worse just because it's shorter
- Holiday week vs normal week traffic — Holiday week inflated
- Q4 (holiday season) vs Q1 for e-commerce — Entirely different customer behavior

**How to catch**:
- Normalize to per-day, per-user, or per-session
- Compare same period last year (YoY) not sequential months
- Flag seasonal factors explicitly

**Formula**:
```
Per-day metric = Total metric / Number of days
Revenue per user = Total revenue / Number of users
Conversion rate = Conversions / Total visitors
```

---

## p-Hacking (Multiple Comparisons)

**What it is:** Running many statistical tests until finding a "significant" result, then reporting only that one.

**Example:**
- Test 20 different user segments for conversion difference
- At p=0.05, expect 1 "significant" result by pure chance alone
- Report: "Segment X shows significant improvement!" (cherry-picked)
- Never mention the other 19 tests that showed nothing

**Statistical reality**: With 20 independent tests at α=0.05, you expect ~1 false positive by chance.

**How to catch:**
- Apply Bonferroni correction: α_corrected = 0.05 / 20 = 0.0025 (much stricter)
- Pre-register hypotheses BEFORE looking at data
- Report ALL tests run, not just significant ones
- If running many tests, acknowledge the multiple comparison problem

**Better approach**:
1. Pre-register your hypothesis
2. Run ONE primary test
3. Report all other tests as exploratory

---

## Spurious Correlation in Time Series

**What it is:** Two variables both trending over time appear correlated, but the relationship is meaningless.

**Example:**
- "Revenue and employee count are 95% correlated!"
- Both grew over 5 years. Controlling for time, there's no relationship.
- Hiring more people didn't cause revenue (hiring was response to growth)

**Classic example**: "Ice cream sales correlate with drowning deaths" (both rise in summer)

**How to catch:**
- Detrend both series before correlating (remove time trend)
- Check if relationship holds within time periods (quarterly vs year-over-year)
- Ask: "Is there a causal mechanism, or just shared time trend?"

**Code**:
```python
import numpy as np
from scipy import stats

# Detrend: remove linear trend
detrended_x = x - np.poly1d(np.polyfit(range(len(x)), x, 1))(range(len(x)))
detrended_y = y - np.poly1d(np.polyfit(range(len(y)), y, 1))(range(len(y)))

# Correlate detrended series
corr = np.corrcoef(detrended_x, detrended_y)[0, 1]
```

---

## Aggregating Percentages

**What it is:** Averaging percentages instead of recalculating from underlying totals.

**Example:**
- Store A: 10 conversions / 100 visitors = 10% conversion
- Store B: 5 conversions / 10 visitors = 50% conversion
- Wrong: "Average conversion is (10% + 50%) / 2 = 30%"
- Right: (10+5) / (100+10) = 15/110 = 13.6%

Why it matters: Different denominators are being hidden.

**How to catch**:
- Never average percentages
- Always sum numerators, sum denominators, recalculate
- Ask: "What's the underlying total being divided?"

**Rule**: If you're tempted to average percentages, you're probably doing it wrong.

---

## Selection Bias in A/B Tests

**What it is:** Treatment and control groups differ systematically BEFORE treatment is applied.

**Examples:**
- Users who opted into new feature vs those who didn't (self-selection)
- Early adopters (Monday signups) vs late week (Friday signups) have different behavior
- Users who saw the experiment (loaded fast enough) vs those who didn't (slow connection)

**How to catch:**
- Verify pre-experiment metrics are balanced
  ```
  Before treatment:
  - Revenue/user: Control $50, Treatment $51 ✓ (similar)
  - Engagement: Control 5 logins/week, Treatment 6 logins/week ✗ (different!)
  ```
- Use intention-to-treat analysis (include everyone assigned)
- Check for differential attrition (who dropped out?)

**Fix**: Randomize assignment! Don't let users self-select.

---

## Confusing Causation

**What it is:** Assuming X causes Y when the relationship might be: Y causes X, Z causes both, or it's coincidental.

**Example:**
- "Power users have higher retention"
- Interpretations:
  1. Power usage causes retention (X → Y)
  2. Retention causes power usage (Y → X) — retained users use more over time
  3. Job role causes both (Z → X,Y) — certain roles are power users AND have lower churn
  4. Coincidence (no relationship)

**How to catch:**
- Temporal order: Does X happen before Y? (Required for causation)
- Can you run an experiment? (Randomize treatment, watch Y change)
- Is there a natural experiment? (Policy change, feature rollout, external shock)
- Control for confounders: Does relationship hold if you control for Z?

**Hierarchy of evidence**:
1. **Randomized experiment** (strongest)
2. **Natural experiment** (good)
3. **Matched comparison groups** (medium)
4. **Regression controlling for confounders** (medium)
5. **Correlation alone** (weak)

---

## Survival/Selection Bias in Cohort Analysis

**What it is:** A cohort's apparent behavior changes because members with certain characteristics left.

**Example:**
- Cohort retention looks stable: 80% → 75% → 70%
- But it's stable because low-value users churned early
- Remaining 80% are high-engagement; actual product churn is higher

**How to catch:**
- Compare metrics of churned vs retained users
- Look at quality metrics, not just quantity
- Ask: "Who's leaving? Are they similar or different from stayers?"

---

## Reference Table: Common Pitfalls by Situation

| Situation | Pitfall | Fix |
|-----------|---------|-----|
| Segmented analysis | Simpson's Paradox | Check all segments; can direction reverse? |
| Cohort analysis | Survivorship Bias | Include churned; segment by quality |
| Time-based comparison | Unequal Periods | Normalize per-day or YoY |
| Multiple metrics tested | p-Hacking | Pre-register hypothesis; report all tests |
| Trending metrics | Spurious Correlation | Detrend; check within-period correlation |
| Averaging metrics | Wrong Average | Sum numerators/denominators; recalculate |
| A/B test setup | Selection Bias | Randomize; verify balance pre-test |
| Finding relationships | Confusing Causation | Temporal order? Experiment? Confounders? |

---

## Pitfall Detection Checklist

When presenting analysis, ask:

- [ ] Are we comparing equivalent time periods?
- [ ] Is our "denominator" hidden in percentages?
- [ ] Could this reverse if we segment differently?
- [ ] Are we only looking at survivors/completers?
- [ ] Did we test only the finding we're reporting?
- [ ] Is this correlation or causation?
- [ ] Could a third variable explain both?
- [ ] Is sample size sufficient for our conclusion?
- [ ] Have we controlled for obvious confounders?
