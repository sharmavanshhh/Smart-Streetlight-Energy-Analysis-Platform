# Smart Streetlight Energy Analysis Platform

## Unsupervised Learning for Smart City Decision Support

A web-based dashboard platform that uses **unsupervised machine learning** to analyze streetlight energy consumption data and provide cluster-based insights for smart city energy optimization.

![Project Type](https://img.shields.io/badge/ML%20Type-Unsupervised%20Learning-blue)
![Algorithms](https://img.shields.io/badge/Algorithms-K--Means%20%7C%20PCA-green)
![Frontend](https://img.shields.io/badge/Frontend-React%20%2B%20Tailwind-cyan)
![Backend](https://img.shields.io/badge/Backend-Flask%20API-red)

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [System Architecture](#system-architecture)
3. [ML Pipeline](#ml-pipeline)
4. [Dataset Design](#dataset-design)
5. [Installation & Setup](#installation--setup)
6. [Usage Guide](#usage-guide)
7. [Viva Preparation](#viva-preparation)
8. [File Structure](#file-structure)

---

## Project Overview

### Objective

Build an intelligent analysis platform that:
- Accepts raw streetlight energy consumption data
- Applies unsupervised ML algorithms to discover hidden patterns
- Produces actionable insights for municipal decision-making
- Helps identify energy wastage and maintenance requirements

### Why Unsupervised Learning?

Unlike supervised learning (which requires labeled training data), this system:
- **Discovers patterns** without predefined categories
- Works with **unlabeled real-world data**
- Automatically **groups similar streetlights** based on consumption behavior
- Provides **decision support**, not predictions

**Key Statement**: *"Unlike supervised models that predict outcomes, this platform discovers hidden energy usage patterns to support smart city decision-making."*

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                            │
│                    (React + Tailwind CSS)                        │
│  ┌───────────┐  ┌───────────────┐  ┌─────────────────────────┐  │
│  │  Upload   │  │ Visualizations│  │    Insights Panel       │  │
│  │   CSV     │  │  (Charts)     │  │  (Recommendations)      │  │
│  └───────────┘  └───────────────┘  └─────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼ HTTP POST /api/analyze
┌─────────────────────────────────────────────────────────────────┐
│                        REST API LAYER                            │
│                      (Flask Backend)                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │ File Handler │  │ Validation   │  │  Response Builder    │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      ML ENGINE                                   │
│              (Completely Decoupled)                              │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  1. Preprocessing → 2. Cluster Selection → 3. K-Means    │   │
│  │        ↓                                        ↓        │   │
│  │  StandardScaler    Elbow + Silhouette      Clustering    │   │
│  │        ↓                                        ↓        │   │
│  │  4. PCA → 5. Interpretation → 6. Insight Generation      │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### Technology Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Frontend | React 18 + Vite | UI Components |
| Styling | Tailwind CSS | Professional analytics theme |
| Charts | Recharts | Data visualization |
| Backend | Flask | REST API |
| ML | scikit-learn | K-Means, PCA, StandardScaler |
| Data | pandas, numpy | Data processing |

---

## ML Pipeline

### Step 1: Data Preprocessing

```python
# StandardScaler normalizes features to mean=0, std=1
# This is CRITICAL for K-Means (distance-based algorithm)
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)
```

**Why scaling?** K-Means uses Euclidean distance. Without scaling, features with larger ranges (e.g., energy in kWh) would dominate over smaller ranges (e.g., fault count).

### Step 2: Optimal Cluster Selection

Two methods are used:

1. **Elbow Method**: Plots inertia vs. K, looking for the "elbow" point
2. **Silhouette Score**: Measures cluster cohesion (-1 to 1, higher is better)

The system selects K with the **highest silhouette score**.

### Step 3: K-Means Clustering

```python
kmeans = KMeans(n_clusters=optimal_k, random_state=42)
cluster_labels = kmeans.fit_predict(scaled_features)
```

**K-Means Algorithm**:
1. Initialize K centroids randomly
2. Assign each point to nearest centroid
3. Update centroids to cluster means
4. Repeat until convergence

### Step 4: PCA for Visualization

```python
pca = PCA(n_components=2)
pca_result = pca.fit_transform(scaled_features)
```

**Why PCA?** Reduces 4D feature space to 2D while preserving maximum variance, enabling visual cluster identification.

### Step 5: Automatic Interpretation

Clusters are labeled based on statistical properties:
- High avg_energy + high hours → "High Energy Consumption"
- High fault_count → "Maintenance Required"
- Low energy + low faults → "Normal Usage" or "Efficient"

**No hardcoded labels** - interpretation is derived from data.

---

## Dataset Design

### Schema (Same for all datasets)

| Column | Type | Description |
|--------|------|-------------|
| Streetlight_ID | string | Unique identifier (SL-XXXXX) |
| Avg_Energy_kWh | float | Average energy consumption |
| Daily_Usage_Hours | float | Operating hours per day |
| Light_Intensity | float | Brightness level (0-100) |
| Fault_Count | int | Number of reported faults |

### Four City Scenarios

#### 1. Normal City (`normal_city.csv`)
- Balanced consumption
- Stable 10-12 hour usage
- Low fault counts
- **Expected Result**: Clean, well-separated clusters

#### 2. Energy Wastage City (`energy_wastage_city.csv`)
- 25% lights with extremely high consumption
- Over-illumination (95% intensity)
- Running 14+ hours daily
- **Expected Result**: Clear high-energy cluster

#### 3. Faulty City (`faulty_city.csv`)
- 35% lights with high fault counts (4-7 faults)
- Low energy (lights not working properly)
- Irregular hours
- **Expected Result**: Maintenance-required cluster

#### 4. Mixed Smart City (`mixed_city.csv`)
- Overlapping, noisy patterns
- Realistic complexity
- **Expected Result**: Tests algorithm robustness

---

## Installation & Setup

### Prerequisites

- Python 3.8+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Start Flask server
python app.py
```

The API will run at `http://localhost:5000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The dashboard will run at `http://localhost:3000`

### Generate Datasets

```bash
# From project root
python generate_datasets.py
```

This creates 4 CSV files in the `/datasets` folder.

### Quick Start (Windows)

**Simply double-click `run.bat`** in the project root to:
1. Start the backend server (Flask)
2. Start the frontend server (Vite)
3. Automatically open the browser

---

## Usage Guide

1. **Start both servers** (backend on port 5000, frontend on port 3000)
2. **Open browser** to `http://localhost:3000`
3. **Upload a CSV file** from the `/datasets` folder
4. **Click "Analyze Data"** to run the ML pipeline
5. **View results**:
   - Statistics summary
   - PCA scatter plot (color-coded clusters)
   - Cluster distribution bar chart
   - Elbow curve and silhouette scores
   - Cluster interpretation table
   - Actionable insights

---

## Documentation

Detailed documentation is available in the `/docs` folder:

| Document | Description |
|----------|-------------|
| `01_normal_city_analysis.md` | Complete analysis of Normal City dataset |
| `02_energy_wastage_analysis.md` | Energy Wastage dataset with cost impact |
| `03_faulty_city_analysis.md` | Faulty City maintenance prioritization |
| `04_mixed_city_analysis.md` | Complex patterns and realistic analysis |
| `05_ml_engine_explained.md` | Technical ML pipeline explanation |
| `06_viva_questions.md` | 36 Q&A for project defense |

**Tip**: Open `.md` files in VS Code and press `Ctrl+Shift+V` to preview formatted markdown.

---

## File Structure

```
Street Light Consumption Analysis/
│
├── backend/
│   ├── app.py              # Flask REST API
│   ├── ml_engine.py        # ML Pipeline (K-Means, PCA)
│   └── requirements.txt    # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.jsx
│   │   │   ├── FileUpload.jsx
│   │   │   ├── WelcomePanel.jsx
│   │   │   ├── AnalysisResults.jsx
│   │   │   ├── StatsSummary.jsx
│   │   │   ├── ClusterChart.jsx
│   │   │   ├── PCAScatterPlot.jsx
│   │   │   ├── ElbowChart.jsx
│   │   │   ├── ClusterDetails.jsx
│   │   │   └── InsightsPanel.jsx
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.js
│
├── datasets/
│   ├── normal_city.csv
│   ├── energy_wastage_city.csv
│   ├── faulty_city.csv
│   └── mixed_city.csv
│
├── docs/
│   ├── 01_normal_city_analysis.md
│   ├── 02_energy_wastage_analysis.md
│   ├── 03_faulty_city_analysis.md
│   ├── 04_mixed_city_analysis.md
│   ├── 05_ml_engine_explained.md
│   └── 06_viva_questions.md
│
├── generate_datasets.py    # Dataset generation script
├── run.bat                 # Quick start script (Windows)
└── README.md               # This file
```

---

## Academic Context

This project demonstrates:
- **Unsupervised Learning** concepts (clustering, dimensionality reduction)
- **Real-world ML system design** (not just notebooks)
- **Full-stack development** (API + UI integration)
- **Data preprocessing** best practices
- **Automatic interpretation** without hardcoded labels

The platform shows how ML can provide actionable insights for smart city management without requiring expensive labeled training data.

---

*Built by Vansh Sharma — Smart City Analytics*
