# Telecom churn summary

This summary is based on synthetic customer data only.

- Model accuracy: 0.920
- ROC AUC: 0.992
- High risk customers: 175
- Medium risk customers: 36
- Low risk customers: 489

## Top retention cases

- C00675 | small-business | 100Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00205 | residential | 10Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00325 | residential | 5Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00591 | small-business | 10Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00606 | residential | 5Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00697 | residential | 10Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00303 | small-business | 10Mbps | risk=high | prob=1.00 | Priority retention call and service review
- C00466 | residential | 10Mbps | risk=high | prob=1.00 | Priority retention call and service review

## Feature importance

- numeric__ticket_count_90d: 3.0273
- categorical__bandwidth_plan_5Mbps: 2.6043
- categorical__bandwidth_plan_10Mbps: 2.5161
- categorical__bandwidth_plan_50Mbps: 2.2629
- numeric__service_quality_score: 2.1352

## Business notes

- Customers with repeated tickets and outage exposure should be routed first.
- Payment delays and low service quality are the easiest levers for retention planning.
- The scored CSV can feed a dashboard, call list, or retention workbook.