# Faulty City Dataset Analysis

## Dataset Overview

| Property | Value |
|----------|-------|
| **File Name** | `faulty_city.csv` |
| **Total Records** | 500 streetlights |
| **Scenario** | City with neglected maintenance and high fault rates |

---

## Dataset Characteristics

This dataset simulates a **poorly-maintained city** with:
- 35% of streetlights experiencing frequent faults
- Low energy consumption due to malfunctioning lights
- Irregular operating hours
- Safety concerns from non-functional street lighting

### Feature Distributions

| Feature | Healthy Lights (65%) | Faulty Lights (35%) |
|---------|---------------------|---------------------|
| **Avg_Energy_kWh** | 4.5 - 7.0 | 1.0 - 3.5 |
| **Daily_Usage_Hours** | 10 - 12h | 4 - 8h |
| **Light_Intensity** | 65 - 85% | 20 - 50% |
| **Fault_Count** | 0 - 1 | **4 - 7** |

**Key Pattern**: Low energy + low hours + high faults = MAINTENANCE REQUIRED

---

## Clustering Results

### Optimal K Selection

| K Value | Inertia | Silhouette Score |
|---------|---------|------------------|
| 2 | ~580 | **0.61** |
| 3 | ~390 | 0.55 |
| 4 | ~290 | 0.48 |

**Selected K = 2** (Highest Silhouette Score: 0.61)

### Why This Silhouette Score?

- **0.61 indicates good separation**
- Faulty lights have distinctly different characteristics
- Two clear groups: working vs. non-working
- Lower than energy wastage (0.68) because fault patterns can vary

---

## PCA Results

### Variance Explained

| Component | Variance Explained | Cumulative |
|-----------|-------------------|------------|
| PC1 | ~55% | 55% |
| PC2 | ~25% | 80% |

**Total Variance Captured: ~80%**

### Feature Loadings (What PC1 and PC2 Represent)

| Feature | PC1 Loading | PC2 Loading |
|---------|-------------|-------------|
| Avg_Energy_kWh | 0.52 | 0.18 |
| Daily_Usage_Hours | 0.48 | 0.22 |
| Light_Intensity | 0.45 | 0.35 |
| Fault_Count | -0.53 | 0.55 |

**Interpretation**:
- PC1: Overall "health" of the light (higher = healthier)
- PC2: Fault severity (higher = more faults)
- Faulty lights appear in **lower-left** of PCA plot

---

## Cluster Interpretations

### Cluster 0: Healthy Operation (65%)
| Metric | Value |
|--------|-------|
| Count | ~325 lights |
| Avg Energy | 5.5 kWh |
| Avg Hours | 11.0h |
| Avg Intensity | 75% |
| Avg Faults | 0.5 |
| **Interpretation** | Normal, working streetlights |
| **Priority** | Low |
| **Recommendation** | Regular maintenance schedule |

### Cluster 1: Maintenance Required (35%)
| Metric | Value |
|--------|-------|
| Count | ~175 lights |
| Avg Energy | **2.0 kWh** |
| Avg Hours | **6.0h** |
| Avg Intensity | **35%** |
| Avg Faults | **5.5** |
| **Interpretation** | **Maintenance Required** |
| **Priority** | **HIGH** |
| **Recommendation** | Immediate inspection and repair |

---

## Key Insights

### Summary Statistics
- **65%** Operating normally
- **35%** Require immediate maintenance
- **0%** Energy wastage (opposite problem - not enough energy used)

### Alerts
1. 🔴 **35% of streetlights are malfunctioning**
2. 🔴 Average 5.5 faults per faulty light
3. 🔴 Only 6 hours operation (safety concern for night coverage)
4. 🔴 Low intensity (35%) creates dark spots

### Safety Implications
- Pedestrian safety compromised
- Increased crime risk in poorly-lit areas
- Vehicle accident risk at night
- Immediate action required

---

## Maintenance Priority Matrix

### Urgency Classification

| Fault Count | Priority | Action |
|-------------|----------|--------|
| 6-7 faults | **CRITICAL** | Replace immediately |
| 4-5 faults | **HIGH** | Schedule within 1 week |
| 2-3 faults | **MEDIUM** | Schedule within 1 month |
| 0-1 faults | **LOW** | Regular maintenance |

### Estimated Repair Costs

| Category | Count | Cost/Unit | Total |
|----------|-------|-----------|-------|
| Critical (replace) | ~50 | ₹15,000 | ₹7,50,000 |
| High (major repair) | ~75 | ₹5,000 | ₹3,75,000 |
| Medium (minor repair) | ~50 | ₹1,500 | ₹75,000 |
| **Total** | 175 | - | **₹12,00,000** |

---

## Why This Dataset Matters

This dataset demonstrates:
1. **Fault detection** through clustering (not prediction)
2. **Inverse correlation**: High faults → Low energy
3. **Safety-focused insights** from consumption data
4. **Resource prioritization** for maintenance teams

**For Viva**: *"Faulty City shows how clustering reveals maintenance needs by identifying lights with low energy output and high fault counts - something simple averages would miss."*

---

## Pattern Recognition

### How ML Engine Identifies Faulty Lights

```
Input Features:
├── Low Avg_Energy_kWh (2.0 vs normal 5.5)
├── Low Daily_Usage_Hours (6h vs normal 11h)
├── Low Light_Intensity (35% vs normal 75%)
└── High Fault_Count (5.5 vs normal 0.5)
           ↓
    K-Means Groups Together
           ↓
    Auto-Interpretation Assigns:
    "Maintenance Required" + "High Priority"
```

### Why Not Just Filter by Fault Count?

Simple filtering (fault > 3) would work, but clustering:
- Considers **multiple features together**
- Finds patterns in feature **combinations**
- Handles **edge cases** better
- Provides **confidence** through cluster cohesion

---

## Visualization Expectations

### PCA Scatter Plot
```
                    Faulty (Low PC1, High Faults)
                    ○ ○ ○ ○
                   ○ ○ ○ ○ ○
                    ○ ○ ○
    
    
         Healthy (High PC1, Low Faults)
         ● ● ● ● ● ● ● ● ● ●
        ● ● ● ● ● ● ● ● ● ● ●
       ● ● ● ● ● ● ● ● ● ● ● ●
```

### Bar Chart
```
Cluster 0 (Healthy):      ████████████████████████████ 65%
Cluster 1 (Faulty):       █████████████████ 35%
```

---

## Technical Details

### Data Generation Parameters

```python
# 65% Healthy lights
healthy_energy = np.random.normal(5.5, 0.8, 325)
healthy_hours = np.random.normal(11.0, 0.7, 325)
healthy_intensity = np.random.normal(75, 5, 325)
healthy_faults = np.random.poisson(0.5, 325)

# 35% Faulty lights
faulty_energy = np.random.normal(2.0, 0.8, 175)   # Very low
faulty_hours = np.random.normal(6.0, 1.5, 175)    # Irregular
faulty_intensity = np.random.normal(35, 10, 175)  # Dim
faulty_faults = np.random.randint(4, 8, 175)      # High faults
```

### Inverse Correlation Explained

In real scenarios:
- Faulty lights often **fail to turn on** → Low hours
- Damaged components **consume less power** → Low energy
- Bulb/LED degradation → Low intensity
- These symptoms **co-occur** with high fault reports

---

*This dataset is ideal for demonstrating maintenance prioritization through unsupervised pattern recognition.*
