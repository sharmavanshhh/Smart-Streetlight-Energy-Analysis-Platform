"""
Machine Learning Engine for Smart Streetlight Energy Analysis
==============================================================

This module implements the unsupervised learning pipeline:
1. Data Preprocessing (Feature Scaling with StandardScaler)
2. Optimal Cluster Selection (Elbow Method + Silhouette Score)
3. K-Means Clustering
4. PCA for Dimensionality Reduction and Visualization
5. Cluster Interpretation and Insight Generation

This engine is completely decoupled from the frontend and can work
with any dataset following the required schema.
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
import warnings

warnings.filterwarnings('ignore')


class StreetlightMLEngine:
    """
    Unsupervised Machine Learning Engine for Streetlight Energy Analysis.
    
    This class encapsulates the complete ML pipeline for analyzing
    streetlight energy consumption data using clustering algorithms.
    """
    
    def __init__(self, max_clusters=10):
        """
        Initialize the ML Engine.
        
        Args:
            max_clusters: Maximum number of clusters to evaluate (default: 10)
        """
        self.max_clusters = max_clusters
        self.scaler = StandardScaler()
        self.kmeans = None
        self.pca = None
        self.optimal_k = None
        self.feature_columns = ['Avg_Energy_kWh', 'Daily_Usage_Hours', 'Light_Intensity', 'Fault_Count']
        
    def preprocess_data(self, df):
        """
        Preprocess the input dataframe.
        
        Steps:
        1. Validate required columns exist
        2. Handle missing values
        3. Extract numeric features
        4. Apply StandardScaler for feature normalization
        
        Args:
            df: pandas DataFrame with streetlight data
            
        Returns:
            Tuple of (scaled_features, original_features, streetlight_ids)
        """
        # Validate required columns
        required_columns = ['Streetlight_ID'] + self.feature_columns
        missing_cols = [col for col in required_columns if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Extract features
        streetlight_ids = df['Streetlight_ID'].values
        features = df[self.feature_columns].copy()
        
        # Handle missing values by filling with column mean
        features = features.fillna(features.mean())
        
        # Store original features before scaling
        original_features = features.values
        
        # Apply StandardScaler
        # This is crucial for K-Means as it uses distance-based calculations
        scaled_features = self.scaler.fit_transform(features)
        
        return scaled_features, original_features, streetlight_ids
    
    def find_optimal_clusters(self, scaled_features, min_k=2, max_k=None):
        """
        Find the optimal number of clusters using Elbow Method and Silhouette Score.
        
        The Elbow Method looks for the "elbow" point where adding more clusters
        doesn't significantly reduce within-cluster sum of squares (inertia).
        
        Silhouette Score measures how similar points are to their own cluster
        compared to other clusters (-1 to 1, higher is better).
        
        Args:
            scaled_features: Normalized feature matrix
            min_k: Minimum clusters to try (default: 2)
            max_k: Maximum clusters to try (default: self.max_clusters)
            
        Returns:
            Dictionary containing elbow curve data and silhouette scores
        """
        if max_k is None:
            max_k = min(self.max_clusters, len(scaled_features) // 10)
        max_k = max(max_k, min_k + 1)
        
        k_range = range(min_k, max_k + 1)
        inertias = []
        silhouette_scores = []
        
        for k in k_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(scaled_features)
            inertias.append(kmeans.inertia_)
            
            # Calculate silhouette score (requires at least 2 clusters)
            if k >= 2:
                score = silhouette_score(scaled_features, kmeans.labels_)
                silhouette_scores.append(score)
            else:
                silhouette_scores.append(0)
        
        # Find optimal k using silhouette score
        best_silhouette_idx = np.argmax(silhouette_scores)
        self.optimal_k = list(k_range)[best_silhouette_idx]
        
        return {
            'k_values': list(k_range),
            'inertias': inertias,
            'silhouette_scores': silhouette_scores,
            'optimal_k': self.optimal_k,
            'best_silhouette_score': max(silhouette_scores)
        }
    
    def perform_clustering(self, scaled_features, n_clusters=None):
        """
        Perform K-Means clustering on the preprocessed data.
        
        Args:
            scaled_features: Normalized feature matrix
            n_clusters: Number of clusters (uses optimal_k if not specified)
            
        Returns:
            Cluster labels for each data point
        """
        if n_clusters is None:
            n_clusters = self.optimal_k if self.optimal_k else 3
        
        self.kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        cluster_labels = self.kmeans.fit_predict(scaled_features)
        
        return cluster_labels
    
    def apply_pca(self, scaled_features, n_components=2):
        """
        Apply Principal Component Analysis for visualization.
        
        PCA reduces the 4-dimensional feature space to 2D while preserving
        as much variance as possible. This allows us to visualize the
        clusters in a 2D scatter plot.
        
        Args:
            scaled_features: Normalized feature matrix
            n_components: Number of PCA components (default: 2)
            
        Returns:
            Dictionary containing PCA results and explained variance
        """
        self.pca = PCA(n_components=n_components)
        pca_result = self.pca.fit_transform(scaled_features)
        
        return {
            'pca_data': pca_result,
            'explained_variance_ratio': self.pca.explained_variance_ratio_.tolist(),
            'total_variance_explained': sum(self.pca.explained_variance_ratio_),
            'component_names': [f'PC{i+1}' for i in range(n_components)]
        }
    
    def interpret_clusters(self, original_features, cluster_labels, streetlight_ids):
        """
        Automatically interpret clusters based on their statistical properties.
        
        This method analyzes each cluster's characteristics and assigns
        meaningful labels like "High Energy Consumption", "Normal Usage",
        or "Low Usage / Faulty Lights" based on the data patterns.
        
        Args:
            original_features: Original (unscaled) feature values
            cluster_labels: Cluster assignment for each point
            streetlight_ids: IDs of streetlights
            
        Returns:
            Dictionary containing cluster statistics and interpretations
        """
        df = pd.DataFrame(original_features, columns=self.feature_columns)
        df['Cluster'] = cluster_labels
        df['Streetlight_ID'] = streetlight_ids
        
        cluster_stats = []
        n_clusters = len(np.unique(cluster_labels))
        
        for cluster_id in range(n_clusters):
            cluster_data = df[df['Cluster'] == cluster_id]
            
            stats = {
                'cluster_id': cluster_id,
                'count': len(cluster_data),
                'percentage': round(len(cluster_data) / len(df) * 100, 1),
                'avg_energy': round(cluster_data['Avg_Energy_kWh'].mean(), 2),
                'avg_hours': round(cluster_data['Daily_Usage_Hours'].mean(), 2),
                'avg_intensity': round(cluster_data['Light_Intensity'].mean(), 2),
                'avg_faults': round(cluster_data['Fault_Count'].mean(), 2),
                'energy_std': round(cluster_data['Avg_Energy_kWh'].std(), 2),
                'streetlight_ids': cluster_data['Streetlight_ID'].tolist()
            }
            
            cluster_stats.append(stats)
        
        # Sort clusters by average energy to assign interpretations
        sorted_clusters = sorted(cluster_stats, key=lambda x: x['avg_energy'], reverse=True)
        
        # Assign interpretations based on relative characteristics
        for i, cluster in enumerate(sorted_clusters):
            # Determine interpretation based on energy and fault patterns
            if cluster['avg_faults'] > 2.5:
                cluster['interpretation'] = 'Maintenance Required'
                cluster['priority'] = 'High'
                cluster['color'] = '#ef4444'  # Red
                cluster['recommendation'] = 'Schedule immediate maintenance inspection'
            elif cluster['avg_energy'] > df['Avg_Energy_kWh'].mean() + df['Avg_Energy_kWh'].std():
                cluster['interpretation'] = 'High Energy Consumption'
                cluster['priority'] = 'Medium'
                cluster['color'] = '#f59e0b'  # Amber
                cluster['recommendation'] = 'Review for energy optimization opportunities'
            elif cluster['avg_energy'] < df['Avg_Energy_kWh'].mean() - df['Avg_Energy_kWh'].std() * 0.5:
                if cluster['avg_faults'] > 1:
                    cluster['interpretation'] = 'Underperforming / Faulty'
                    cluster['priority'] = 'High'
                    cluster['color'] = '#ef4444'  # Red
                    cluster['recommendation'] = 'Investigate low output and repair'
                else:
                    cluster['interpretation'] = 'Low Energy / Efficient'
                    cluster['priority'] = 'Low'
                    cluster['color'] = '#22c55e'  # Green
                    cluster['recommendation'] = 'Optimal performance - monitor regularly'
            else:
                cluster['interpretation'] = 'Normal Usage'
                cluster['priority'] = 'Low'
                cluster['color'] = '#3b82f6'  # Blue
                cluster['recommendation'] = 'Standard operation - no action required'
        
        # Re-sort by cluster_id for consistent output
        cluster_stats = sorted(cluster_stats, key=lambda x: x['cluster_id'])
        
        return cluster_stats
    
    def generate_insights(self, cluster_stats, total_records):
        """
        Generate actionable textual insights from cluster analysis.
        
        Args:
            cluster_stats: List of cluster statistics
            total_records: Total number of streetlights analyzed
            
        Returns:
            Dictionary containing various insights and recommendations
        """
        insights = {
            'summary': [],
            'warnings': [],
            'recommendations': [],
            'statistics': {}
        }
        
        # Calculate overall statistics
        high_energy_count = sum(c['count'] for c in cluster_stats 
                                if 'High Energy' in c.get('interpretation', ''))
        maintenance_count = sum(c['count'] for c in cluster_stats 
                               if 'Maintenance' in c.get('interpretation', '') or 
                               'Faulty' in c.get('interpretation', ''))
        normal_count = sum(c['count'] for c in cluster_stats 
                          if 'Normal' in c.get('interpretation', ''))
        efficient_count = sum(c['count'] for c in cluster_stats 
                             if 'Efficient' in c.get('interpretation', ''))
        
        insights['statistics'] = {
            'total_streetlights': total_records,
            'high_energy_count': high_energy_count,
            'high_energy_percentage': round(high_energy_count / total_records * 100, 1),
            'maintenance_required_count': maintenance_count,
            'maintenance_percentage': round(maintenance_count / total_records * 100, 1),
            'normal_operation_count': normal_count,
            'normal_percentage': round(normal_count / total_records * 100, 1),
            'efficient_count': efficient_count,
            'efficient_percentage': round(efficient_count / total_records * 100, 1)
        }
        
        # Generate summary insights
        insights['summary'].append(
            f"Analyzed {total_records} streetlights across {len(cluster_stats)} distinct usage patterns."
        )
        
        if high_energy_count > 0:
            insights['summary'].append(
                f"{insights['statistics']['high_energy_percentage']}% of streetlights "
                f"({high_energy_count} units) show above-average energy consumption."
            )
        
        if maintenance_count > 0:
            insights['summary'].append(
                f"{insights['statistics']['maintenance_percentage']}% of streetlights "
                f"({maintenance_count} units) require maintenance attention."
            )
        
        # Generate warnings
        if insights['statistics']['high_energy_percentage'] > 25:
            insights['warnings'].append(
                "High proportion of energy-intensive streetlights detected. "
                "Consider energy audit and dimming schedule optimization."
            )
        
        if insights['statistics']['maintenance_percentage'] > 20:
            insights['warnings'].append(
                "Significant number of streetlights showing maintenance indicators. "
                "Prioritize inspection schedule for affected units."
            )
        
        # Generate recommendations
        insights['recommendations'].append(
            "Implement adaptive lighting schedules based on cluster characteristics."
        )
        
        if high_energy_count > 0:
            insights['recommendations'].append(
                "Consider LED upgrades for high-consumption cluster to reduce energy usage by up to 50%."
            )
        
        if maintenance_count > 0:
            insights['recommendations'].append(
                "Deploy maintenance crews to high-fault clusters as priority."
            )
        
        insights['recommendations'].append(
            "Use this cluster analysis for predictive maintenance planning."
        )
        
        return insights
    
    def analyze(self, df):
        """
        Run the complete analysis pipeline on the input data.
        
        This is the main entry point that orchestrates all steps:
        1. Preprocess data
        2. Find optimal clusters
        3. Perform K-Means clustering
        4. Apply PCA for visualization
        5. Interpret clusters
        6. Generate insights
        
        Args:
            df: pandas DataFrame with streetlight data
            
        Returns:
            Complete analysis results as a dictionary
        """
        # Step 1: Preprocess
        scaled_features, original_features, streetlight_ids = self.preprocess_data(df)
        
        # Step 2: Find optimal clusters
        elbow_data = self.find_optimal_clusters(scaled_features)
        
        # Step 3: Perform clustering
        cluster_labels = self.perform_clustering(scaled_features)
        
        # Step 4: Apply PCA
        pca_results = self.apply_pca(scaled_features)
        
        # Step 5: Interpret clusters
        cluster_stats = self.interpret_clusters(original_features, cluster_labels, streetlight_ids)
        
        # Step 6: Generate insights
        insights = self.generate_insights(cluster_stats, len(df))
        
        # Compile results
        results = {
            'success': True,
            'dataset_info': {
                'total_records': len(df),
                'features_used': self.feature_columns,
                'optimal_clusters': self.optimal_k
            },
            'elbow_analysis': {
                'k_values': elbow_data['k_values'],
                'inertias': elbow_data['inertias'],
                'silhouette_scores': elbow_data['silhouette_scores'],
                'optimal_k': elbow_data['optimal_k'],
                'best_silhouette_score': round(elbow_data['best_silhouette_score'], 4)
            },
            'pca_results': {
                'data': pca_results['pca_data'].tolist(),
                'explained_variance': pca_results['explained_variance_ratio'],
                'total_variance_explained': round(pca_results['total_variance_explained'] * 100, 2),
                'labels': cluster_labels.tolist()
            },
            'clusters': cluster_stats,
            'insights': insights
        }
        
        return results


# Standalone function for quick analysis
def analyze_streetlight_data(csv_path_or_dataframe):
    """
    Convenience function to analyze streetlight data.
    
    Args:
        csv_path_or_dataframe: Either a path to CSV file or a pandas DataFrame
        
    Returns:
        Analysis results dictionary
    """
    if isinstance(csv_path_or_dataframe, str):
        df = pd.read_csv(csv_path_or_dataframe)
    else:
        df = csv_path_or_dataframe
    
    engine = StreetlightMLEngine()
    return engine.analyze(df)
