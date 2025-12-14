# ML Engine: Complete Technical Explanation

## Overview

The ML Engine (`ml_engine.py`) implements a complete unsupervised learning pipeline.

---

## Pipeline Architecture

```
Raw CSV → Preprocessing → K Selection → K-Means → PCA → Interpretation → Insights
```

---

## Step 1: Data Preprocessing (StandardScaler)

### What It Does
Transforms raw values to standard format: mean=0, std=1

### Formula
```
z = (x - μ) / σ
```

### Why Critical for K-Means?
K-Means uses Euclidean distance. Without scaling:
- Energy (0-20 range) dominates
- Faults (0-7 range) is ignored

**After scaling**: All features contribute equally.

---

## Step 2: Optimal K Selection

### Elbow Method
Plots **inertia** (within-cluster variance) vs K.

```
Inertia = Σ (distance from each point to centroid)²
```

Look for the "elbow" where decrease slows.

### Silhouette Score
Measures cluster quality (-1 to +1).

```
s(i) = (b - a) / max(a, b)

a = avg distance to same-cluster points
b = avg distance to nearest-other-cluster points
```

| Score | Meaning |
|-------|---------|
| > 0.7 | Excellent separation |
| 0.5-0.7 | Good structure |
| 0.25-0.5 | Reasonable (real-world) |
| < 0.25 | Weak structure |

**We select K with highest silhouette score.**

---

## Step 3: K-Means Clustering

### Algorithm
```
1. Initialize K random centroids
2. Assign each point to nearest centroid
3. Update centroids to cluster means
4. Repeat until convergence
```

### Key Parameters
- `n_clusters`: Number of clusters (from Step 2)
- `random_state=42`: Reproducibility
- `n_init=10`: Run 10 times, pick best

---

## Step 4: PCA (Dimensionality Reduction)

### Purpose
Reduce 4D features to 2D for visualization.

### How It Works
1. Find directions of maximum variance (eigenvectors)
2. Project data onto top 2 directions

### Variance Explained
```
PC1: 45% + PC2: 30% = 75% total
```
This means our 2D plot captures 75% of original information.

### What PC1/PC2 Represent
- **PC1**: Linear combination emphasizing energy/hours
- **PC2**: Linear combination emphasizing faults

---

## Step 5: Automatic Interpretation

### Logic
```python
if fault_ratio > 2.0:
    return "Maintenance Required", "High"
elif energy_ratio > 1.5:
    return "High Energy Consumption", "High"
elif energy_ratio < 0.7 and fault_ratio < 0.5:
    return "Efficient Operation", "Low"
else:
    return "Normal Usage", "Low"
```

**Key**: Uses ratios (cluster avg / global avg), not absolute values.

---

## Step 6: Insight Generation

Automatically generates:
- **Statistics**: % high energy, % maintenance, % normal
- **Recommendations**: Based on cluster distributions
- **Warnings**: For high-priority clusters

---

## Why These Algorithm Choices?

| Choice | Reason |
|--------|--------|
| K-Means | Fast, interpretable, industry standard |
| PCA | Linear, explainable, variance metric |
| StandardScaler | Essential for distance-based algorithms |
| Silhouette | Objective K selection |

---

## Key Code Snippets

### Preprocessing
```python
scaler = StandardScaler()
scaled = scaler.fit_transform(features)
```

### Clustering
```python
kmeans = KMeans(n_clusters=k, random_state=42)
labels = kmeans.fit_predict(scaled)
```

### PCA
```python
pca = PCA(n_components=2)
pca_result = pca.fit_transform(scaled)
variance = pca.explained_variance_ratio_
```

---

## Error Handling

| Issue | Handling |
|-------|----------|
| Missing columns | Clear error message |
| Too few rows | Minimum K=2 |
| Non-numeric data | Type validation |

---

*The ML Engine is stateless and decoupled—any valid CSV produces structured insights.*
