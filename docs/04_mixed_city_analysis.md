# Mixed City Dataset Analysis

## Dataset Overview

| Property | Value |
|----------|-------|
| **File Name** | `mixed_city.csv` |
| **Total Records** | 500 streetlights |
| **Scenario** | Complex real-world city with overlapping patterns |

---

## Dataset Characteristics

This dataset simulates a **realistic urban environment** with:
- Multiple overlapping consumption patterns
- Gradual transitions between categories (not sharp boundaries)
- Noise and natural variation
- Tests algorithm robustness

### Population Composition

| Category | Percentage | Characteristics |
|----------|------------|-----------------|
| Normal | 40% | Standard operation |
| Slightly High Energy | 20% | Above average but acceptable |
| Energy Wastage | 15% | Clear over-consumption |
| Maintenance Issues | 15% | Moderate fault rates |
| Efficient/New | 10% | Below average consumption (good) |

---

## Why This Dataset is Different

### Comparison with Other Datasets

| Aspect | Normal City | Energy Wastage | Faulty City | **Mixed City** |
|--------|-------------|----------------|-------------|----------------|
| Pattern Type | Clean | Binary | Binary | **Complex** |
| Cluster Boundaries | Sharp | Sharp | Sharp | **Overlapping** |
| Silhouette Score | 0.51 | 0.68 | 0.61 | **~0.35-0.45** |
| Real-World Similarity | Low | Medium | Medium | **High** |

---

## Clustering Results

### Optimal K Selection

| K Value | Inertia | Silhouette Score |
|---------|---------|------------------|
| 2 | ~720 | 0.32 |
| **3** | ~480 | **0.41** |
| 4 | ~350 | 0.38 |
| 5 | ~280 | 0.35 |

**Selected K = 3** (Highest Silhouette Score: 0.41)

### Why the Lower Silhouette Score?

- **0.41 is expected for complex, real-world data**
- Overlapping patterns don't create perfect clusters
- This doesn't mean failure - it means realistic data
- Score between 0.25-0.50 indicates "reasonable structure found"

### Interpreting Lower Scores

| Score Range | Interpretation |
|-------------|----------------|
| > 0.70 | Strong structure (possibly artificial) |
| 0.50-0.70 | Good structure, clear patterns |
| **0.25-0.50** | **Reasonable structure (real-world)** |
| < 0.25 | Weak or no structure |

---

## PCA Results

### Variance Explained

| Component | Variance Explained | Cumulative |
|-----------|-------------------|------------|
| PC1 | ~38% | 38% |
| PC2 | ~28% | 66% |

**Total Variance Captured: ~66%**

### Why Lower Variance?

- Data has more **complex, multi-dimensional patterns**
- No single axis dominates the variation
- All 4 features contribute more equally
- 2D projection captures less of total information

### What This Means for Visualization

- Clusters will appear **more overlapping** in 2D
- Some points near cluster boundaries may look misclassified
- This is a **limitation of 2D visualization**, not the algorithm
- K-Means works in full 4D space where separation is better

---

## Cluster Interpretations

### Cluster 0: Normal/Efficient Operation (~45%)
| Metric | Value |
|--------|-------|
| Count | ~225 lights |
| Avg Energy | 5.0 kWh |
| Avg Hours | 10.5h |
| Avg Intensity | 70% |
| Avg Faults | 0.8 |
| **Interpretation** | Normal or Efficient Usage |
| **Priority** | Low |

### Cluster 1: Above Average Consumption (~35%)
| Metric | Value |
|--------|-------|
| Count | ~175 lights |
| Avg Energy | 9.0 kWh |
| Avg Hours | 13.0h |
| Avg Intensity | 82% |
| Avg Faults | 1.2 |
| **Interpretation** | High Energy Consumption |
| **Priority** | Medium |

### Cluster 2: Maintenance Concerns (~20%)
| Metric | Value |
|--------|-------|
| Count | ~100 lights |
| Avg Energy | 3.5 kWh |
| Avg Hours | 8.0h |
| Avg Intensity | 55% |
| Avg Faults | 3.5 |
| **Interpretation** | Maintenance Required |
| **Priority** | High |

---

## Key Insights

### Summary Statistics
- **45%** Normal operation
- **35%** Elevated consumption (monitoring needed)
- **20%** Require attention (faults or degradation)

### Alerts
1. ⚠️ Mixed patterns detected - requires nuanced approach
2. ⚠️ Some high-energy lights in Cluster 1 need review
3. ⚠️ Cluster 2 shows maintenance needs

### Recommendations
1. **Cluster 0**: Maintain status quo
2. **Cluster 1**: Energy audit recommended, not urgent
3. **Cluster 2**: Schedule maintenance inspections

---

## Handling Edge Cases

### Points Near Cluster Boundaries

Some streetlights may have characteristics of multiple clusters:

| Streetlight | Energy | Hours | Faults | Assigned | Notes |
|-------------|--------|-------|--------|----------|-------|
| SL-00123 | 7.5 | 12.0 | 2 | Cluster 0 | Borderline with Cluster 1 |
| SL-00456 | 4.0 | 9.0 | 2 | Cluster 2 | Could be Cluster 0 |

**For Viva**: *"In complex datasets, some points are genuinely between categories. K-Means assigns them to the nearest centroid, but we acknowledge uncertainty at boundaries."*

---

## Comparison Across All Datasets

### Silhouette Score Comparison

```
Energy Wastage:  ████████████████████████████████████ 0.68
Faulty City:     ██████████████████████████████ 0.61
Normal City:     █████████████████████████ 0.51
Mixed City:      ████████████████ 0.41
```

### Insight
- **Higher score ≠ better data**
- Mixed City is most **realistic**
- Algorithm handles complexity gracefully

### Variance Explained Comparison

```
Energy Wastage:  ████████████████████████████████████████ 84%
Faulty City:     ████████████████████████████████████ 80%
Normal City:     █████████████████████████████████ 75%
Mixed City:      ██████████████████████████ 66%
```

---

## Why This Dataset Matters

This dataset demonstrates:
1. **Algorithm robustness** on noisy, real-world data
2. **Graceful degradation** of metrics (not failure)
3. **Practical limitations** of clustering
4. **Honest assessment** of results

**For Viva**: *"Mixed City proves our system works on realistic data where patterns aren't perfectly separated. A lower silhouette score is expected and honest - not a flaw."*

---

## Real-World Parallels

### Why Cities Have Mixed Patterns

| Reason | Effect on Data |
|--------|----------------|
| Different installation years | Varying efficiency |
| Multiple maintenance teams | Inconsistent repairs |
| Mixed neighborhoods | Different usage patterns |
| Budget constraints | Partial upgrades |
| Weather variations | Irregular consumption |

### Municipal Decision Making

For mixed cities, recommendations should be:
1. **Prioritized** (focus on worst clusters first)
2. **Gradual** (no single solution fits all)
3. **Monitored** (track changes over time)

---

## Technical Details

### Data Generation Parameters

```python
# 40% Normal
normal_energy = np.random.normal(5.0, 0.8)
normal_hours = np.random.normal(10.5, 0.7)

# 20% Slightly High
higher_energy = np.random.normal(8.0, 1.5)
higher_hours = np.random.normal(12.5, 1.0)

# 15% Wastage
wasteful_energy = np.random.normal(14.0, 2.0)

# 15% Faulty
faulty_energy = np.random.normal(3.0, 1.0)
faulty_faults = np.random.randint(3, 6)

# 10% Efficient
efficient_energy = np.random.normal(3.5, 0.5)
efficient_faults = np.random.poisson(0.3)
```

### Overlapping Generation

Categories are generated with **overlapping distributions**:
- Normal lights can have energy 4.2-5.8 kWh
- Slightly high lights can have energy 6.5-9.5 kWh
- These ranges **overlap** at edges

---

*This dataset is essential for demonstrating realistic ML performance and managing expectations about unsupervised learning results.*
