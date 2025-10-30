Potential biases

Training data bias: If dataset reflects only certain teams, products, or time periods, model may over-prioritize issues from frequently represented areas.

Feature bias: If ticket metadata (creator, team) correlates with priority historically due to human bias, the model will learn those patterns.

Labeling bias: Manual labeling of issue priority is subjective — inconsistent definitions create noisy labels.

Mitigation with IBM AI Fairness 360

Dataset checks: Use AIF360 to compute bias metrics across protected attributes (e.g., team, region).

Preprocessing algorithms: Apply reweighting or disparate impact remover to mitigate bias in training data.

In-processing: Use fairness-aware classifiers or constraints.

Post-processing: Calibrated Equalized Odds or Reject Option Classification to adjust predictions to meet fairness criteria.

Monitoring: Continuous fairness monitoring in production and human-in-the-loop review for flagged cases.

Operational steps

Keep humans in the loop for high-impact decisions.

Log predictions and decisions for auditability.

Periodically retrain and re-evaluate with diverse data.