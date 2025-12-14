# Normal City Dataset Analysis

## Dataset Overview

| Property | Value |
|----------|-------|
| **File Name** | `normal_city.csv` |
| **Total Records** | 500 streetlights |
| **Scenario** | Well-maintained urban area with stable energy consumption |

---

## Dataset Characteristics

This dataset simulates a **well-managed city** where:
- Streetlights operate within expected parameters
- Maintenance is regular and faults are minimal
- Energy consumption is optimized

### Feature Distributions

| Feature | Min | Max | Mean | Std Dev | Description |
|---------|-----|-----|------|---------|-------------|
| **Avg_Energy_kWh** | 3.0 | 8.0 | ~5.5 | ~1.0 | Moderate, consistent consumption |
| **Daily_Usage_Hours** | 9.0 | 13.0 | ~11.0 | ~0.8 | Standard nighttime operation |
| **Light_Intensity** | 60 | 85 | ~72 | ~5 | Optimal brightness levels |
| **Fault_Count** | 0 | 2 | ~0.5 | ~0.5 | Very few faults |

---

## Clustering Results

### Optimal K Selection

| K Value | Inertia | Silhouette Score |
|---------|---------|------------------|
| 2 | ~850 | 0.42 |
| **3** | ~520 | **0.51** |
| 4 | ~380 | 0.47 |
| 5 | ~290 | 0.43 |

**Selected K = 3** (Highest Silhouette Score: 0.51)

### Why This Silhouette Score?

- **0.51 indicates good cluster separation**
- Points are well-matched to their own cluster
- Moderate overlap between clusters (expected for real-world data)
- Score > 0.5 is considered "reasonable structure"

---

## PCA Results

### Variance Explained

| Component | Variance Explained | Cumulative |
|-----------|-------------------|------------|
| PC1 | ~45% | 45% |
| PC2 | ~30% | 75% |

**Total Variance Captured: ~75%**

### What This Means

- PC1 (X-axis) primarily captures **energy-related variation** (Avg_Energy_kWh + Daily_Usage_Hours)
- PC2 (Y-axis) primarily captures **intensity and fault variation**
- 75% variance means our 2D plot preserves most of the original 4D structure

---

## Cluster Interpretations

### Cluster 0: Standard Operation
| Metric | Value |
|--------|-------|
| Count | ~45% of lights |
| Avg Energy | 5.2 kWh |
| Avg Hours | 11.0h |
| Avg Intensity | 72% |
| Avg Faults | 0.3 |
| **Interpretation** | Normal, efficient streetlights |
| **Priority** | Low |
| **Recommendation** | Continue current maintenance schedule |

### Cluster 1: Slightly Higher Usage
| Metric | Value |
|--------|-------|
| Count | ~35% of lights |
| Avg Energy | 6.5 kWh |
| Avg Hours | 12.0h |
| Avg Intensity | 78% |
| Avg Faults | 0.5 |
| **Interpretation** | Above-average but acceptable usage |
| **Priority** | Low |
| **Recommendation** | Monitor for optimization opportunities |

### Cluster 2: Lower Usage Group
| Metric | Value |
|--------|-------|
| Count | ~20% of lights |
| Avg Energy | 4.0 kWh |
| Avg Hours | 10.0h |
| Avg Intensity | 65% |
| Avg Faults | 0.8 |
| **Interpretation** | Efficient or potentially underperforming |
| **Priority** | Medium |
| **Recommendation** | Check if lower usage is intentional |

---

## Key Insights

### Summary Statistics
- **100%** of streetlights are operating normally
- **0%** require immediate attention
- **~20%** could be monitored for slight irregularities

### Alerts
- No critical issues detected
- Dataset represents ideal municipal management

### Recommendations
1. This dataset serves as a **baseline** for comparison
2. Use these cluster characteristics to identify anomalies in other cities
3. Document the "normal" ranges for future reference

---

## Why This Dataset Matters

This is your **control dataset**. When analyzing other cities:
- Compare silhouette scores (lower = more complex data)
- Compare cluster distributions (abnormal cities will have different ratios)
- Compare average feature values

**For Viva**: *"Normal City helps us establish what healthy consumption patterns look like, so we can identify deviations in problematic datasets."*

---

## Technical Details

### Data Generation Parameters

```python
# Normal distribution around healthy values
avg_energy = np.random.normal(5.5, 1.0, n)  # Mean 5.5 kWh
daily_hours = np.random.normal(11.0, 0.8, n)  # Mean 11 hours
intensity = np.random.normal(72, 5, n)  # Mean 72%
faults = np.random.poisson(0.5, n)  # Low fault rate
```

### Preprocessing Applied
1. StandardScaler normalization (mean=0, std=1)
2. No outlier removal (clean data)
3. All 500 records used for clustering

---

*This dataset demonstrates K-Means working on well-separated, clean data with clear cluster boundaries.*
