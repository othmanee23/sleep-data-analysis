# Sleep Data Analysis Report

Generated on: 2026-06-03 13:52:47

## Dataset Dimensions
- Original dataset: 30 rows, 12 columns, 19 missing values, 1 duplicate rows.
- Cleaned dataset: 30 rows, 12 columns, 19 missing values, 1 duplicate rows.

## Missing Values Summary
| column | missing_count | missing_percentage |
| --- | --- | --- |
| Sleep Disorder | 16 | 53.33 |
| Quality of Sleep | 1 | 3.33 |
| Heart Rate | 1 | 3.33 |
| BMI Category | 1 | 3.33 |
| Age | 0 | 0.0 |
| Gender | 0 | 0.0 |
| Occupation | 0 | 0.0 |
| Sleep Duration | 0 | 0.0 |
| Stress Level | 0 | 0.0 |
| Physical Activity Level | 0 | 0.0 |
| Daily Steps | 0 | 0.0 |
| Blood Pressure | 0 | 0.0 |

## Duplicate Summary
- Duplicate rows in cleaned dataset: 1

## Numerical Statistics
| index | mean | median | mode | variance | std_dev | min | q1 | q2 | q3 | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Age | 36.233 | 35.5 | 27.0 | 57.013 | 7.551 | 24.0 | 30.25 | 35.5 | 41.75 | 52.0 |
| Sleep Duration | 6.387 | 6.35 | 5.7 | 0.369 | 0.608 | 5.4 | 5.9 | 6.35 | 6.875 | 7.5 |
| Quality of Sleep | 6.207 | 6.0 | 5.0 | 1.884 | 1.373 | 4.0 | 5.0 | 6.0 | 7.0 | 8.0 |
| Stress Level | 6.667 | 7.0 | 8.0 | 2.506 | 1.583 | 4.0 | 5.25 | 7.0 | 8.0 | 9.0 |
| Physical Activity Level | 37.0 | 35.5 | 30.0 | 250.276 | 15.82 | 12.0 | 24.25 | 35.5 | 49.5 | 65.0 |
| Heart Rate | 77.586 | 76.0 | 69.0 | 55.037 | 7.419 | 67.0 | 72.0 | 76.0 | 84.0 | 91.0 |
| Daily Steps | 7056.667 | 7100.0 | 6400.0 | 5320471.264 | 2306.615 | 3200.0 | 5050.0 | 7100.0 | 8625.0 | 12000.0 |

## Correlation Insights
- Strongest positive correlations: [('Physical Activity Level vs Physical Activity Level', nan), ('Heart Rate vs Heart Rate', nan), ('Daily Steps vs Daily Steps', nan)]
- Strongest negative correlations: [('Heart Rate vs Quality of Sleep', -0.969), ('Physical Activity Level vs Stress Level', -0.969), ('Stress Level vs Physical Activity Level', -0.969)]

## Preprocessing History
- Loaded dataset: sample_sleep_data.csv

## Main Observations About Sleep Data
- Sleep indicators should be interpreted as analytical variables, not diagnostic evidence.
- Missing values, duplicate rows, and outliers can materially change descriptive summaries.
- Relationships between stress, activity, and sleep measures should be reviewed in context.