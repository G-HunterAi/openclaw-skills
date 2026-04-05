# Changelog

All notable changes to the Data Analysis skill are documented in this file.

## [1.0.0] - 2026-03-21

### Added
- Initial release of Data Analysis skill
- Core principle: "Analysis without a decision is just arithmetic"
- When to Use / When NOT to Use section
- Prerequisites and installation instructions (Python 3.10+, pandas, scipy, matplotlib)
- Methodology-first approach with 4-point clarification framework
- Statistical rigor checklist (sample size, comparison groups, multiple comparisons, effect size, uncertainty, confounders)
- 8 key analytical pitfalls with detailed explanations and fixes:
  - Simpson's Paradox
  - Survivorship Bias
  - Comparing Unequal Periods
  - p-Hacking/Multiple Comparisons
  - Spurious Correlation in Time Series
  - Aggregating Percentages
  - Selection Bias
  - Confusing Causation
- Approach selection guide (question type → technique mapping)
- 3 comprehensive worked examples with real scenarios:
  - A/B Test Evaluation
  - Cohort Retention Analysis
  - Churn Prediction with Classification
- Output standards (insight first, quantify uncertainty, state limitations)
- Red flags to escalate
- Works Well With section linking complementary skills

### Analysis Techniques (in references/ directory)

#### techniques.md
- Hypothesis testing with selection table and implementation
- Cohort analysis with types and interpretation
- Funnel analysis with drop-off identification
- Regression analysis (linear, logistic, Poisson)
- Segmentation/Clustering with elbow method
- Anomaly detection (statistical, IQR, domain rules)
- Time series analysis with decomposition
- Technique selection guide by question type

#### pitfalls.md
- Detailed examples of 8 common analytical mistakes
- Real-world cases (UC Berkeley admissions, stock market folklore)
- Detection strategies for each pitfall
- Formulas and code examples
- Pitfall detection checklist
- Pitfall reference table by situation

### Features
- Statistical hypothesis testing framework
- Cohort analysis templates
- Regression analysis guidance
- Segmentation discovery methods
- Anomaly detection approaches
- Time series decomposition
- Multiple comparison correction
- Confounding variable control
- Effect size calculations
- Confidence interval methodology

### Documentation
- README.md with quick start and examples
- LICENSE file (MIT)
- CHANGELOG.md (this file)
- 2 comprehensive reference files in references/ directory

## Future Enhancements

- Statistical power calculation tools
- Automated assumption checking
- Visualization templates
- Interactive Jupyter notebooks with examples
- Bayesian analysis framework
- Causal inference methods
- Advanced segmentation (RFM, behavioral)
- Time series forecasting
- SQL query patterns for common analyses
