"""
Dataset Generator for Smart Streetlight Energy Utilization Analysis Platform
=============================================================================

This script generates 4 synthetic but realistic datasets representing different
city scenarios for unsupervised learning analysis.

Each dataset follows the same schema:
- Streetlight_ID: Unique identifier for each streetlight
- Avg_Energy_kWh: Average energy consumption in kilowatt-hours
- Daily_Usage_Hours: Average daily operating hours
- Light_Intensity: Brightness level (0-100 scale)
- Fault_Count: Number of reported faults/malfunctions

The datasets are designed to produce different clustering patterns when analyzed.
"""

import numpy as np
import pandas as pd
import os

# Set random seed for reproducibility
np.random.seed(42)

def generate_streetlight_ids(n):
    """Generate unique streetlight IDs in format SL-XXXXX"""
    return [f"SL-{str(i).zfill(5)}" for i in range(1, n + 1)]

def create_normal_city_dataset(n=500):
    """
    Dataset 1: Normal City
    -----------------------
    - Balanced energy consumption
    - Stable usage hours (typically 10-12 hours)
    - Low fault counts
    - Produces clean, well-separated clusters
    
    Expected clusters:
    - Cluster A: Residential areas (moderate energy, ~10 hours)
    - Cluster B: Commercial areas (higher energy, ~12 hours)
    - Cluster C: Parks/Low-traffic (lower energy, ~8 hours)
    """
    ids = generate_streetlight_ids(n)
    
    # Create three distinct groups for clean clustering
    n1, n2, n3 = n // 3, n // 3, n - 2 * (n // 3)
    
    # Residential area lights
    energy_res = np.random.normal(8.5, 1.2, n1)
    hours_res = np.random.normal(10, 0.8, n1)
    intensity_res = np.random.normal(65, 8, n1)
    faults_res = np.random.poisson(0.5, n1)
    
    # Commercial area lights
    energy_com = np.random.normal(12.5, 1.5, n2)
    hours_com = np.random.normal(12, 0.6, n2)
    intensity_com = np.random.normal(85, 5, n2)
    faults_com = np.random.poisson(0.3, n2)
    
    # Parks/Low-traffic lights
    energy_park = np.random.normal(5.0, 0.8, n3)
    hours_park = np.random.normal(8, 1.0, n3)
    intensity_park = np.random.normal(45, 10, n3)
    faults_park = np.random.poisson(0.4, n3)
    
    # Combine all groups
    df = pd.DataFrame({
        'Streetlight_ID': ids,
        'Avg_Energy_kWh': np.clip(np.concatenate([energy_res, energy_com, energy_park]), 1, 25),
        'Daily_Usage_Hours': np.clip(np.concatenate([hours_res, hours_com, hours_park]), 4, 16),
        'Light_Intensity': np.clip(np.concatenate([intensity_res, intensity_com, intensity_park]), 10, 100),
        'Fault_Count': np.concatenate([faults_res, faults_com, faults_park])
    })
    
    # Shuffle the dataframe
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    return df

def create_energy_wastage_city_dataset(n=500):
    """
    Dataset 2: Energy Wastage City
    -------------------------------
    - Some streetlights with extremely high energy consumption
    - Over-illumination scenarios
    - Clear high-energy cluster should appear
    
    Expected patterns:
    - A distinct cluster of energy-wasting lights
    - Some lights running during daytime unnecessarily
    - High intensity settings that waste power
    """
    ids = generate_streetlight_ids(n)
    
    # Normal efficient lights (60%)
    n_normal = int(n * 0.6)
    energy_normal = np.random.normal(7.5, 1.5, n_normal)
    hours_normal = np.random.normal(10, 1.0, n_normal)
    intensity_normal = np.random.normal(60, 10, n_normal)
    faults_normal = np.random.poisson(0.3, n_normal)
    
    # High energy wastage lights (25%)
    n_wastage = int(n * 0.25)
    energy_wastage = np.random.normal(18, 3, n_wastage)  # Very high consumption
    hours_wastage = np.random.normal(14, 1.5, n_wastage)  # Running too long
    intensity_wastage = np.random.normal(95, 3, n_wastage)  # Over-illumination
    faults_wastage = np.random.poisson(0.2, n_wastage)
    
    # Moderate wastage lights (15%)
    n_moderate = n - n_normal - n_wastage
    energy_moderate = np.random.normal(13, 2, n_moderate)
    hours_moderate = np.random.normal(12, 1.0, n_moderate)
    intensity_moderate = np.random.normal(80, 8, n_moderate)
    faults_moderate = np.random.poisson(0.4, n_moderate)
    
    df = pd.DataFrame({
        'Streetlight_ID': ids,
        'Avg_Energy_kWh': np.clip(np.concatenate([energy_normal, energy_wastage, energy_moderate]), 1, 30),
        'Daily_Usage_Hours': np.clip(np.concatenate([hours_normal, hours_wastage, hours_moderate]), 4, 18),
        'Light_Intensity': np.clip(np.concatenate([intensity_normal, intensity_wastage, intensity_moderate]), 10, 100),
        'Fault_Count': np.concatenate([faults_normal, faults_wastage, faults_moderate])
    })
    
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    return df

def create_faulty_city_dataset(n=500):
    """
    Dataset 3: Faulty / Underutilized City
    ----------------------------------------
    - Low energy usage (lights not working properly)
    - High fault counts
    - Irregular usage hours
    - Clear maintenance-required cluster
    
    Expected patterns:
    - Cluster of faulty lights needing replacement
    - Underperforming lights
    - Some lights barely functioning
    """
    ids = generate_streetlight_ids(n)
    
    # Healthy lights (40%)
    n_healthy = int(n * 0.4)
    energy_healthy = np.random.normal(9, 1.5, n_healthy)
    hours_healthy = np.random.normal(10, 0.8, n_healthy)
    intensity_healthy = np.random.normal(70, 8, n_healthy)
    faults_healthy = np.random.poisson(0.2, n_healthy)
    
    # Faulty lights needing maintenance (35%)
    n_faulty = int(n * 0.35)
    energy_faulty = np.random.normal(3, 1.5, n_faulty)  # Low energy = not working well
    hours_faulty = np.random.normal(6, 2, n_faulty)  # Irregular hours
    intensity_faulty = np.random.normal(30, 15, n_faulty)  # Dim lights
    faults_faulty = np.random.poisson(4, n_faulty)  # High fault count
    
    # Severely degraded lights (25%)
    n_degraded = n - n_healthy - n_faulty
    energy_degraded = np.random.normal(2, 0.8, n_degraded)  # Very low energy
    hours_degraded = np.random.normal(4, 2, n_degraded)  # Barely running
    intensity_degraded = np.random.normal(20, 10, n_degraded)  # Very dim
    faults_degraded = np.random.poisson(7, n_degraded)  # Very high faults
    
    df = pd.DataFrame({
        'Streetlight_ID': ids,
        'Avg_Energy_kWh': np.clip(np.concatenate([energy_healthy, energy_faulty, energy_degraded]), 0.5, 20),
        'Daily_Usage_Hours': np.clip(np.concatenate([hours_healthy, hours_faulty, hours_degraded]), 1, 14),
        'Light_Intensity': np.clip(np.concatenate([intensity_healthy, intensity_faulty, intensity_degraded]), 5, 100),
        'Fault_Count': np.concatenate([faults_healthy, faults_faulty, faults_degraded])
    })
    
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    return df

def create_mixed_city_dataset(n=500):
    """
    Dataset 4: Mixed Smart City
    ----------------------------
    - Noisy, overlapping patterns
    - Realistic and complex distribution
    - Demonstrates robustness of unsupervised learning
    
    This dataset represents a real-world scenario where patterns
    are not clearly separable, testing the clustering algorithm's
    ability to find meaningful groups in noisy data.
    """
    ids = generate_streetlight_ids(n)
    
    # Create overlapping distributions
    # Group 1: High activity areas
    n1 = n // 4
    energy_1 = np.random.normal(11, 3, n1)
    hours_1 = np.random.normal(11, 2, n1)
    intensity_1 = np.random.normal(75, 15, n1)
    faults_1 = np.random.poisson(1, n1)
    
    # Group 2: Residential mixed
    n2 = n // 4
    energy_2 = np.random.normal(8, 2.5, n2)
    hours_2 = np.random.normal(9, 2, n2)
    intensity_2 = np.random.normal(60, 18, n2)
    faults_2 = np.random.poisson(1.5, n2)
    
    # Group 3: Some problem areas
    n3 = n // 4
    energy_3 = np.random.normal(5, 2, n3)
    hours_3 = np.random.normal(7, 2.5, n3)
    intensity_3 = np.random.normal(45, 20, n3)
    faults_3 = np.random.poisson(3, n3)
    
    # Group 4: Random outliers and mixed
    n4 = n - n1 - n2 - n3
    energy_4 = np.random.uniform(2, 18, n4)
    hours_4 = np.random.uniform(4, 14, n4)
    intensity_4 = np.random.uniform(20, 95, n4)
    faults_4 = np.random.poisson(2, n4)
    
    df = pd.DataFrame({
        'Streetlight_ID': ids,
        'Avg_Energy_kWh': np.clip(np.concatenate([energy_1, energy_2, energy_3, energy_4]), 1, 25),
        'Daily_Usage_Hours': np.clip(np.concatenate([hours_1, hours_2, hours_3, hours_4]), 2, 16),
        'Light_Intensity': np.clip(np.concatenate([intensity_1, intensity_2, intensity_3, intensity_4]), 10, 100),
        'Fault_Count': np.concatenate([faults_1, faults_2, faults_3, faults_4])
    })
    
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    return df

def main():
    """Generate all datasets and save to CSV files"""
    
    # Create datasets directory
    datasets_dir = os.path.join(os.path.dirname(__file__), 'datasets')
    os.makedirs(datasets_dir, exist_ok=True)
    
    print("=" * 60)
    print("Generating Smart Streetlight Datasets")
    print("=" * 60)
    
    # Generate and save each dataset
    datasets = {
        'normal_city.csv': create_normal_city_dataset(),
        'energy_wastage_city.csv': create_energy_wastage_city_dataset(),
        'faulty_city.csv': create_faulty_city_dataset(),
        'mixed_city.csv': create_mixed_city_dataset()
    }
    
    for filename, df in datasets.items():
        filepath = os.path.join(datasets_dir, filename)
        df.to_csv(filepath, index=False)
        print(f"\n✓ Created: {filename}")
        print(f"  - Records: {len(df)}")
        print(f"  - Columns: {list(df.columns)}")
        print(f"  - Energy range: {df['Avg_Energy_kWh'].min():.2f} - {df['Avg_Energy_kWh'].max():.2f} kWh")
        print(f"  - Avg faults: {df['Fault_Count'].mean():.2f}")
    
    print("\n" + "=" * 60)
    print("All datasets generated successfully!")
    print(f"Location: {datasets_dir}")
    print("=" * 60)

if __name__ == "__main__":
    main()
