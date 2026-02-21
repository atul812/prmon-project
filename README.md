# prmon Anomaly Detection Experiment

## Objective
Monitor process resource usage using prmon, generate time-series data, inject anomalies, and detect them using statistical methods.

---

## Setup
prmon was built inside a Docker Ubuntu 22.04 environment.

Sampling command:

prmon --interval 1 \
  --filename data/high_memory.txt \
  --json-summary data/high_memory.json \
  -- python3 memory_burner.py

---

## Dataset Generation

### Normal workload
Moderate memory allocation.

### Anomalous workload
High memory allocation using:
memory_burner.py

This gradually allocates large memory and holds it to create a spike.

---

## Metric Used
PSS (Proportional Set Size)

---

## Anomaly Detection Method
Z-score based detection:

z = (value - mean) / std

Threshold:
|z| > 2

Implemented in:
analyze.py

---

## Results
- Time-series plotted
- Anomalies highlighted in red
- Total anomalies detected: 1

Output file:
pss_anomalies.png

---

## Visualization
The plot shows memory growth over time with detected outliers.

---

## Discussion

Advantages:
- Simple and interpretable
- Works well for spike detection

Limitations:
- Sensitive to distribution
- Not suitable for complex patterns

---

## AI Assistance Disclosure
ChatGPT (GPT-5.2) was used for:
- Command guidance
- Code generation for dataset analysis
- Project structuring

All commands and outputs were manually executed and verified.
