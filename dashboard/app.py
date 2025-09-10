"""
Health Habits Dashboard - Streamlit Application

This Streamlit app provides an interactive dashboard for visualizing
and analyzing health habits survey data.
"""

import streamlit as st
import pandas as pd
import numpy as np
import os
from typing import Dict, List


@st.cache_data
def load_data() -> pd.DataFrame:
    """
    Load survey data for the dashboard.
    
    Returns:
        pd.DataFrame: Survey data
    """
    try:
        df = pd.read_csv("data/health_survey.csv")
        return df
    except FileNotFoundError:
        st.error("Error: Could not find data/health_survey.csv file. Please make sure the data file exists.")
        st.stop()
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.stop()


def apply_filters(df: pd.DataFrame, age_range: tuple, selected_genders: List[str], selected_education: List[str]) -> pd.DataFrame:
    """
    Apply filters to the dataframe based on user selections.
    
    Args:
        df (pd.DataFrame): Original survey data
        age_range (tuple): Age range (min_age, max_age)
        selected_genders (List[str]): Selected gender options
        selected_education (List[str]): Selected education levels
        
    Returns:
        pd.DataFrame: Filtered data
    """
    filtered_df = df.copy()
    
    # Age filter
    min_age, max_age = age_range
    filtered_df = filtered_df[(filtered_df['Age'] >= min_age) & (filtered_df['Age'] <= max_age)]
    
    # Gender filter
    if selected_genders:
        filtered_df = filtered_df[filtered_df['Gender'].isin(selected_genders)]
    
    # Education filter
    if selected_education:
        filtered_df = filtered_df[filtered_df['EducationLevel'].isin(selected_education)]
    
    return filtered_df


def display_summary_stats(df: pd.DataFrame) -> None:
    """
    Display summary statistics for the filtered data.
    
    Args:
        df (pd.DataFrame): Filtered survey data
    """
    st.subheader("📊 Summary Statistics")
    
    # Basic info
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Records", len(df))
    
    with col2:
        avg_age = df['Age'].mean()
        st.metric("Average Age", f"{avg_age:.1f}")
    
    with col3:
        avg_screen_time = df['DailyScreenTime'].mean()
        st.metric("Avg Screen Time", f"{avg_screen_time:.1f} hrs")
    
    with col4:
        avg_mental_health = df['MentalHealthScore'].mean()
        st.metric("Avg Mental Health", f"{avg_mental_health:.1f}")
    
    # Detailed statistics
    st.subheader("📈 Detailed Statistics")
    
    # Select numerical columns for statistics
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    stats_df = df[numerical_cols].describe()
    
    st.dataframe(stats_df, use_container_width=True)


def display_eda_images() -> None:
    """
    Display EDA visualization images from the analysis folder.
    """
    st.subheader("📊 Exploratory Data Analysis Visualizations")
    st.markdown("These visualizations were generated from the complete dataset analysis:")
    
    # Define image paths and their corresponding titles
    image_configs = [
        {
            "path": "analysis/correlation_heatmap.png",
            "title": "Correlation Heatmap",
            "description": "Correlation matrix showing relationships between all numerical features in the health survey data."
        },
        {
            "path": "analysis/screen_time_histogram.png", 
            "title": "Daily Screen Time Distribution",
            "description": "Histogram showing the distribution of daily screen time across all survey participants."
        },
        {
            "path": "analysis/activity_by_education.png",
            "title": "Physical Activity by Education Level",
            "description": "Bar chart comparing average physical activity hours across different education levels."
        },
        {
            "path": "analysis/family_meals_histogram.png",
            "title": "Family Meals Per Week Distribution", 
            "description": "Histogram showing the distribution of family meals per week across all survey participants."
        }
    ]
    
    # Display each image with title and description
    for i, config in enumerate(image_configs):
        if os.path.exists(config["path"]):
            st.markdown(f"### {config['title']}")
            st.markdown(f"*{config['description']}*")
            
            # Display the image
            st.image(config["path"], use_column_width=True)
            
            # Add spacing between images (except for the last one)
            if i < len(image_configs) - 1:
                st.markdown("---")
        else:
            st.warning(f"⚠️ Image not found: {config['path']}")
    
    st.markdown("---")
    st.markdown("💡 **Note:** These visualizations are based on the complete dataset (500 records) and provide insights into overall health patterns and correlations.")


def display_cluster_analysis(df: pd.DataFrame) -> None:
    """
    Display cluster-wise analysis if Cluster column exists in the data.
    
    Args:
        df (pd.DataFrame): Survey data (may or may not contain Cluster column)
    """
    if 'Cluster' not in df.columns:
        return  # Exit if no Cluster column exists
    
    st.subheader("🎯 Cluster Analysis")
    st.markdown("Analysis of lifestyle clusters identified through KMeans clustering:")
    
    # Define features for cluster analysis
    cluster_features = ['DailyScreenTime', 'PhysicalActivityHours', 'FamilyMealsPerWeek', 'SleepHours', 'MentalHealthScore']
    
    # Calculate cluster-wise averages
    cluster_means = df.groupby('Cluster')[cluster_features].mean().round(2)
    
    # Display cluster distribution
    cluster_counts = df['Cluster'].value_counts().sort_index()
    st.markdown("**Cluster Distribution:**")
    col1, col2, col3 = st.columns(3)
    
    for i, (cluster_id, count) in enumerate(cluster_counts.items()):
        percentage = (count / len(df)) * 100
        with [col1, col2, col3][i % 3]:
            st.metric(f"Cluster {cluster_id}", f"{count} ({percentage:.1f}%)")
    
    # Display cluster averages table
    st.markdown("**Cluster-wise Average Values:**")
    st.dataframe(cluster_means, use_container_width=True)
    
    # Cluster interpretations and recommendations
    st.markdown("**Cluster Interpretations & Recommendations:**")
    
    # Generate interpretations based on cluster characteristics
    for cluster_id in sorted(cluster_means.index):
        cluster_data = cluster_means.loc[cluster_id]
        
        # Create interpretation based on values
        screen_time = cluster_data['DailyScreenTime']
        activity = cluster_data['PhysicalActivityHours']
        family_meals = cluster_data['FamilyMealsPerWeek']
        sleep = cluster_data['SleepHours']
        mental_health = cluster_data['MentalHealthScore']
        
        # Determine characteristics
        screen_level = "High" if screen_time > 7 else "Moderate" if screen_time > 5 else "Low"
        activity_level = "High" if activity > 2 else "Moderate" if activity > 1.5 else "Low"
        meals_level = "High" if family_meals > 10 else "Moderate" if family_meals > 7 else "Low"
        sleep_level = "Good" if sleep > 7 else "Moderate" if sleep > 6 else "Poor"
        mental_level = "Good" if mental_health > 70 else "Moderate" if mental_health > 50 else "Poor"
        
        # Create interpretation
        interpretation = f"**Cluster {cluster_id}:** {screen_level} screen time, {activity_level} activity, {meals_level} family meals, {sleep_level} sleep, {mental_level} mental health"
        
        st.markdown(interpretation)
        
        # Generate recommendations
        recommendations = []
        
        if screen_time > 7:
            recommendations.append("• Reduce daily screen time to under 7 hours")
        if activity < 1.5:
            recommendations.append("• Increase physical activity to at least 1.5 hours daily")
        if family_meals < 7:
            recommendations.append("• Aim for at least 7 family meals per week")
        if sleep < 6:
            recommendations.append("• Improve sleep quality and aim for 7+ hours nightly")
        if mental_health < 60:
            recommendations.append("• Focus on stress management and mental wellness activities")
        
        # Add positive reinforcement for good habits
        if screen_time <= 5:
            recommendations.append("• Great job maintaining low screen time!")
        if activity >= 2:
            recommendations.append("• Excellent physical activity levels!")
        if family_meals >= 10:
            recommendations.append("• Wonderful family meal habits!")
        if sleep >= 7:
            recommendations.append("• Keep up the good sleep routine!")
        if mental_health >= 70:
            recommendations.append("• Strong mental health indicators!")
        
        # Display recommendations
        if recommendations:
            for rec in recommendations:
                st.markdown(rec)
        
        st.markdown("---")
    
    # Overall insights
    st.markdown("**💡 Key Insights:**")
    
    # Find best and worst performing clusters
    best_mental_health_cluster = cluster_means['MentalHealthScore'].idxmax()
    worst_mental_health_cluster = cluster_means['MentalHealthScore'].idxmin()
    
    best_sleep_cluster = cluster_means['SleepHours'].idxmax()
    worst_sleep_cluster = cluster_means['SleepHours'].idxmin()
    
    st.markdown(f"• **Best Mental Health:** Cluster {best_mental_health_cluster} (Score: {cluster_means.loc[best_mental_health_cluster, 'MentalHealthScore']:.1f})")
    st.markdown(f"• **Best Sleep:** Cluster {best_sleep_cluster} (Hours: {cluster_means.loc[best_sleep_cluster, 'SleepHours']:.1f})")
    st.markdown(f"• **Needs Attention:** Cluster {worst_mental_health_cluster} (Mental Health Score: {cluster_means.loc[worst_mental_health_cluster, 'MentalHealthScore']:.1f})")


def main():
    """Main Streamlit application function."""
    st.set_page_config(
        page_title="Health Habits Dashboard",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Title and description
    st.title("🏥 Health Habits Dashboard")
    st.markdown("""
    Welcome to the Health Habits Dashboard! This interactive tool allows you to explore and analyze 
    health survey data from 500 individuals. Use the filters in the sidebar to focus on specific 
    demographic groups and examine their health habits and lifestyle patterns.
    """)
    
    # Load data
    df = load_data()
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    
    # Age range slider
    st.sidebar.subheader("Age Range")
    age_range = st.sidebar.slider(
        "Select age range",
        min_value=int(df['Age'].min()),
        max_value=int(df['Age'].max()),
        value=(int(df['Age'].min()), int(df['Age'].max())),
        step=1
    )
    
    # Gender multi-select
    st.sidebar.subheader("Gender")
    available_genders = df['Gender'].unique().tolist()
    selected_genders = st.sidebar.multiselect(
        "Select gender(s)",
        options=available_genders,
        default=available_genders
    )
    
    # Education level multi-select
    st.sidebar.subheader("Education Level")
    available_education = df['EducationLevel'].unique().tolist()
    selected_education = st.sidebar.multiselect(
        "Select education level(s)",
        options=available_education,
        default=available_education
    )
    
    # Apply filters
    filtered_df = apply_filters(df, age_range, selected_genders, selected_education)
    
    # Display filter results
    st.sidebar.markdown("---")
    st.sidebar.metric("Filtered Records", len(filtered_df))
    
    if len(filtered_df) == 0:
        st.warning("⚠️ No data matches your current filter criteria. Please adjust your filters.")
        return
    
    # Main content area
    st.subheader("📋 Data Preview")
    st.markdown(f"Showing {len(filtered_df)} records out of {len(df)} total records")
    
    # Display filtered dataframe
    st.dataframe(filtered_df, use_container_width=True)
    
    # Summary statistics
    display_summary_stats(filtered_df)
    
    # Additional insights
    st.subheader("🔍 Quick Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Gender Distribution:**")
        gender_counts = filtered_df['Gender'].value_counts()
        st.bar_chart(gender_counts)
    
    with col2:
        st.markdown("**Education Distribution:**")
        education_counts = filtered_df['EducationLevel'].value_counts()
        st.bar_chart(education_counts)
    
    # Correlation with mental health
    st.subheader("🧠 Mental Health Correlations")
    
    numerical_cols = ['DailyScreenTime', 'PhysicalActivityHours', 'FamilyMealsPerWeek', 'SleepHours']
    mental_health_corr = filtered_df[numerical_cols + ['MentalHealthScore']].corr()['MentalHealthScore'].drop('MentalHealthScore')
    
    corr_df = pd.DataFrame({
        'Feature': mental_health_corr.index,
        'Correlation with Mental Health': mental_health_corr.values
    }).sort_values('Correlation with Mental Health', key=abs, ascending=False)
    
    st.dataframe(corr_df, use_container_width=True)
    
    # Display cluster analysis if Cluster column exists
    display_cluster_analysis(filtered_df)
    
    # Display EDA images
    display_eda_images()
    
    # Footer
    st.markdown("---")
    st.markdown("💡 **Tip:** Use the sidebar filters to explore different demographic groups and their health patterns!")


if __name__ == "__main__":
    main()
