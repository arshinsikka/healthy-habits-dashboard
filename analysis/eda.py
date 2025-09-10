"""
Exploratory Data Analysis for Health Habits Survey

This module contains functions for analyzing health survey data,
including data loading, statistical analysis, and visualization.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple
import os
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def load_survey_data(filepath: str) -> pd.DataFrame:
    """
    Load health survey data from CSV file.
    
    Args:
        filepath (str): Path to the CSV file containing survey data
        
    Returns:
        pd.DataFrame: Loaded survey data
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Successfully loaded data from {filepath}")
        print(f"Dataset shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File {filepath} not found")
        raise
    except Exception as e:
        print(f"Error loading data: {e}")
        raise


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess the survey data.
    
    Args:
        df (pd.DataFrame): Raw survey data
        
    Returns:
        pd.DataFrame: Cleaned survey data
    """
    # Check for missing values
    missing_values = df.isnull().sum()
    if missing_values.sum() > 0:
        print("Missing values found:")
        print(missing_values[missing_values > 0])
    else:
        print("No missing values found in the dataset")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        print(f"Found {duplicates} duplicate rows")
        df = df.drop_duplicates()
        print(f"Removed duplicates. New shape: {df.shape}")
    else:
        print("No duplicate rows found")
    
    return df


def generate_summary_statistics(df: pd.DataFrame) -> Dict:
    """
    Generate summary statistics for the survey data.
    
    Args:
        df (pd.DataFrame): Survey data
        
    Returns:
        Dict: Dictionary containing summary statistics
    """
    print("\n" + "="*50)
    print("DESCRIPTIVE STATISTICS")
    print("="*50)
    
    # Overall dataset info
    print(f"Dataset Overview:")
    print(f"- Total records: {len(df)}")
    print(f"- Total features: {len(df.columns)}")
    print(f"- Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Data types
    print(f"\nData Types:")
    print(df.dtypes)
    
    # Descriptive statistics for numerical columns
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    print(f"\nDescriptive Statistics for Numerical Features:")
    print(df[numerical_cols].describe())
    
    # Categorical columns summary
    categorical_cols = df.select_dtypes(include=['object']).columns
    if len(categorical_cols) > 0:
        print(f"\nCategorical Features Summary:")
        for col in categorical_cols:
            print(f"\n{col}:")
            print(df[col].value_counts())
    
    return {
        'numerical_columns': numerical_cols.tolist(),
        'categorical_columns': categorical_cols.tolist(),
        'shape': df.shape,
        'missing_values': df.isnull().sum().to_dict()
    }


def create_correlation_heatmap(df: pd.DataFrame, save_path: str = "analysis/correlation_heatmap.png") -> None:
    """
    Create and save a correlation heatmap of all numerical features.
    
    Args:
        df (pd.DataFrame): Survey data
        save_path (str): Path to save the heatmap image
    """
    # Select only numerical columns
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    if len(numerical_cols) < 2:
        print("Warning: Need at least 2 numerical columns for correlation analysis")
        return
    
    # Calculate correlation matrix
    correlation_matrix = df[numerical_cols].corr()
    
    # Create the heatmap
    plt.figure(figsize=(12, 10))
    
    # Create a mask for the upper triangle
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    
    # Create heatmap with seaborn
    sns.heatmap(correlation_matrix, 
                mask=mask,
                annot=True, 
                cmap='RdBu_r', 
                center=0,
                square=True,
                fmt='.2f',
                cbar_kws={"shrink": .8},
                linewidths=0.5)
    
    plt.title('Correlation Heatmap of Health Survey Features', 
              fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    
    # Ensure the directory exists
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    
    # Save the plot
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Correlation heatmap saved to: {save_path}")
    
    # Show the plot
    plt.show()
    
    # Print correlation insights
    print(f"\nCorrelation Analysis Insights:")
    print(f"- Strongest positive correlation: {correlation_matrix.unstack().sort_values(ascending=False).iloc[1]:.3f}")
    print(f"- Strongest negative correlation: {correlation_matrix.unstack().sort_values(ascending=True).iloc[0]:.3f}")
    
    # Find correlations with mental health score if it exists
    if 'MentalHealthScore' in correlation_matrix.columns:
        mental_health_corr = correlation_matrix['MentalHealthScore'].drop('MentalHealthScore').sort_values(key=abs, ascending=False)
        print(f"\nCorrelations with Mental Health Score:")
        for feature, corr in mental_health_corr.items():
            direction = "positive" if corr > 0 else "negative"
            print(f"- {feature}: {corr:.3f} ({direction})")


def create_screen_time_histogram(df: pd.DataFrame, save_path: str = "analysis/screen_time_histogram.png") -> None:
    """
    Create a histogram of DailyScreenTime.
    
    Args:
        df (pd.DataFrame): Survey data
        save_path (str): Path to save the histogram
    """
    plt.figure(figsize=(10, 6))
    
    # Create histogram
    plt.hist(df['DailyScreenTime'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
    
    # Add vertical line for mean
    mean_screen_time = df['DailyScreenTime'].mean()
    plt.axvline(mean_screen_time, color='red', linestyle='--', linewidth=2, 
                label=f'Mean: {mean_screen_time:.2f} hours')
    
    plt.title('Distribution of Daily Screen Time', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Daily Screen Time (hours)', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Save the plot
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Screen time histogram saved to: {save_path}")
    plt.show()


def create_activity_by_education_barplot(df: pd.DataFrame, save_path: str = "analysis/activity_by_education.png") -> None:
    """
    Create a bar plot of average PhysicalActivityHours grouped by EducationLevel.
    
    Args:
        df (pd.DataFrame): Survey data
        save_path (str): Path to save the bar plot
    """
    # Calculate average physical activity by education level
    activity_by_education = df.groupby('EducationLevel')['PhysicalActivityHours'].mean().sort_values(ascending=False)
    
    plt.figure(figsize=(10, 6))
    
    # Create bar plot
    bars = plt.bar(activity_by_education.index, activity_by_education.values, 
                   color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'], alpha=0.8, edgecolor='black')
    
    # Add value labels on top of bars
    for bar, value in zip(bars, activity_by_education.values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, 
                f'{value:.2f}', ha='center', va='bottom', fontweight='bold')
    
    plt.title('Average Physical Activity Hours by Education Level', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Education Level', fontsize=12)
    plt.ylabel('Average Physical Activity Hours', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    # Save the plot
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Activity by education bar plot saved to: {save_path}")
    plt.show()


def create_family_meals_histogram(df: pd.DataFrame, save_path: str = "analysis/family_meals_histogram.png") -> None:
    """
    Create a histogram of FamilyMealsPerWeek.
    
    Args:
        df (pd.DataFrame): Survey data
        save_path (str): Path to save the histogram
    """
    plt.figure(figsize=(10, 6))
    
    # Create histogram
    plt.hist(df['FamilyMealsPerWeek'], bins=15, alpha=0.7, color='lightgreen', edgecolor='black')
    
    # Add vertical line for mean
    mean_meals = df['FamilyMealsPerWeek'].mean()
    plt.axvline(mean_meals, color='red', linestyle='--', linewidth=2, 
                label=f'Mean: {mean_meals:.2f} meals/week')
    
    plt.title('Distribution of Family Meals Per Week', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Family Meals Per Week', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Save the plot
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Family meals histogram saved to: {save_path}")
    plt.show()


def create_visualizations(df: pd.DataFrame) -> None:
    """
    Create various visualizations for the survey data.
    
    Args:
        df (pd.DataFrame): Survey data
    """
    print("\n" + "="*50)
    print("CREATING ADDITIONAL VISUALIZATIONS")
    print("="*50)
    
    # Create screen time histogram
    create_screen_time_histogram(df)
    
    # Create activity by education bar plot
    create_activity_by_education_barplot(df)
    
    # Create family meals histogram
    create_family_meals_histogram(df)
    
    print("\nAll additional visualizations completed!")


def perform_kmeans_clustering(df: pd.DataFrame, n_clusters: int = 3, random_state: int = 42) -> pd.DataFrame:
    """
    Perform KMeans clustering on lifestyle features and add cluster labels to DataFrame.
    
    Args:
        df (pd.DataFrame): Survey data
        n_clusters (int): Number of clusters (default: 3)
        random_state (int): Random state for reproducibility (default: 42)
        
    Returns:
        pd.DataFrame: DataFrame with added cluster labels
    """
    print("\n" + "="*50)
    print("KMEANS CLUSTERING ANALYSIS")
    print("="*50)
    
    # Define features for clustering (excluding MentalHealthScore)
    clustering_features = ['DailyScreenTime', 'PhysicalActivityHours', 'FamilyMealsPerWeek', 'SleepHours']
    
    # Extract features for clustering
    X = df[clustering_features].copy()
    
    print(f"Clustering features: {clustering_features}")
    print(f"Number of clusters: {n_clusters}")
    print(f"Data shape for clustering: {X.shape}")
    
    # Standardize the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Perform KMeans clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=random_state, n_init=10)
    cluster_labels = kmeans.fit_predict(X_scaled)
    
    # Add cluster labels to the original DataFrame
    df_with_clusters = df.copy()
    df_with_clusters['Cluster'] = cluster_labels
    
    # Print cluster information
    print(f"\nCluster distribution:")
    cluster_counts = pd.Series(cluster_labels).value_counts().sort_index()
    for cluster_id, count in cluster_counts.items():
        percentage = (count / len(df)) * 100
        print(f"Cluster {cluster_id}: {count} individuals ({percentage:.1f}%)")
    
    # Print cluster-wise average values
    print(f"\nCluster-wise average values:")
    print("-" * 80)
    
    cluster_means = df_with_clusters.groupby('Cluster')[clustering_features].mean()
    
    # Format the output nicely
    print(f"{'Feature':<25} {'Cluster 0':<12} {'Cluster 1':<12} {'Cluster 2':<12}")
    print("-" * 80)
    
    for feature in clustering_features:
        values = [f"{cluster_means.loc[i, feature]:.2f}" for i in range(n_clusters)]
        print(f"{feature:<25} {values[0]:<12} {values[1]:<12} {values[2]:<12}")
    
    # Add interpretation
    print(f"\nCluster Interpretation:")
    print("-" * 50)
    
    # Find the cluster with highest/lowest values for each feature
    for feature in clustering_features:
        max_cluster = cluster_means[feature].idxmax()
        min_cluster = cluster_means[feature].idxmin()
        max_value = cluster_means.loc[max_cluster, feature]
        min_value = cluster_means.loc[min_cluster, feature]
        
        print(f"{feature}:")
        print(f"  Highest: Cluster {max_cluster} ({max_value:.2f})")
        print(f"  Lowest:  Cluster {min_cluster} ({min_value:.2f})")
    
    # Calculate cluster centroids in original scale
    centroids_original = scaler.inverse_transform(kmeans.cluster_centers_)
    centroids_df = pd.DataFrame(centroids_original, columns=clustering_features)
    centroids_df.index = [f'Cluster {i}' for i in range(n_clusters)]
    
    print(f"\nCluster Centroids (original scale):")
    print(centroids_df.round(2))
    
    return df_with_clusters


def analyze_health_correlations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze correlations between different health habits.
    
    Args:
        df (pd.DataFrame): Survey data
        
    Returns:
        pd.DataFrame: Correlation matrix
    """
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    return df[numerical_cols].corr()


def main():
    """
    Main function to perform exploratory data analysis on health survey data.
    """
    print("Health Habits Survey - Exploratory Data Analysis")
    print("="*60)
    
    # Load the data
    data_file = "data/health_survey.csv"
    df = load_survey_data(data_file)
    
    # Clean the data
    df = clean_data(df)
    
    # Generate summary statistics
    summary_stats = generate_summary_statistics(df)
    
    # Create correlation heatmap
    create_correlation_heatmap(df)
    
    # Create additional visualizations
    create_visualizations(df)
    
    # Perform KMeans clustering
    df_with_clusters = perform_kmeans_clustering(df, n_clusters=3)
    
    print("\n" + "="*60)
    print("EDA Analysis Complete!")
    print("="*60)


if __name__ == "__main__":
    main()
