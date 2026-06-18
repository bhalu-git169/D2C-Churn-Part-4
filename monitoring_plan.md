# API Monitoring & Responsible Use Plan

## 1. Post-Deployment Monitoring Metrics
To ensure the Churn Prediction API remains accurate and reliable in a production environment, the following metrics must be tracked:

* **Data Drift:** We will monitor the distribution of incoming API payloads. If the average `total_spend` or `total_tickets` deviates by more than 15% from our training baseline (e.g., due to macroeconomic changes or a new product launch), it signals that the data has drifted.
* **Prediction Distribution:** We will track the ratio of "High Risk" vs "Low Risk" classifications. If the model suddenly predicts that 80% of our active users are high-risk (compared to the historical ~20%), an alert will be triggered to pause automated campaigns.
* **API Errors & Latency:** We will track 4xx (validation) and 5xx (server) errors. High 422 errors mean the CRM is sending malformed data. Latency must remain under 200ms per request.
* **Business Outcomes:** We will measure the actual 60-day retention rate of customers scored as "High Risk" who received an intervention vs. a control group.
* **Retraining Triggers:** The model will be automatically flagged for retraining if the ROC-AUC drops below 0.70 on a rolling 30-day evaluation window, or if severe data drift is detected.

## 2. Responsible Use Guidelines
**How the Retention Team SHOULD use the API:**
* Use the API as an "early warning system" to prioritize human outreach to high-value customers.
* Use the batch prediction endpoint to generate target lists for specialized, educational email campaigns.

**How the Retention Team SHOULD NOT use the API:**
* Do not use the API to completely automate high-value discount distribution without human oversight, as the model is not 100% accurate and this will cause revenue cannibalization (False Positives).
* Do not use a "High Risk" score to deprioritize or deny customer support to struggling users.