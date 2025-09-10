"""
Mock Data Generator for Health Habits Survey

This module generates realistic mock data for health habits surveys,
useful for testing and development purposes.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import random


class HealthSurveyDataGenerator:
    """Generator for mock health survey data."""
    
    def __init__(self, seed: Optional[int] = None):
        """
        Initialize the data generator.
        
        Args:
            seed (Optional[int]): Random seed for reproducible results
        """
        if seed is not None:
            np.random.seed(seed)
            random.seed(seed)
    
    def generate_demographics(self, n_samples: int) -> Dict[str, List]:
        """
        Generate demographic data for survey participants.
        
        Args:
            n_samples (int): Number of participants
            
        Returns:
            Dict[str, List]: Dictionary containing demographic data
        """
        # TODO: Implement demographic data generation
        # - Age groups
        # - Gender
        # - Education level
        # - Income brackets
        # - Geographic location
        pass
    
    def generate_health_habits(self, n_samples: int) -> Dict[str, List]:
        """
        Generate health habits data for survey participants.
        
        Args:
            n_samples (int): Number of participants
            
        Returns:
            Dict[str, List]: Dictionary containing health habits data
        """
        # TODO: Implement health habits data generation
        # - Exercise frequency
        # - Sleep duration
        # - Diet quality
        # - Stress levels
        # - Smoking/drinking habits
        pass
    
    def generate_survey_responses(self, n_samples: int) -> pd.DataFrame:
        """
        Generate complete survey responses.
        
        Args:
            n_samples (int): Number of survey responses to generate
            
        Returns:
            pd.DataFrame: Complete survey data
        """
        # TODO: Implement complete survey data generation
        # Combine demographics and health habits
        # Add realistic correlations between variables
        pass
    
    def save_to_csv(self, df: pd.DataFrame, filepath: str) -> None:
        """
        Save generated data to CSV file.
        
        Args:
            df (pd.DataFrame): Data to save
            filepath (str): Path to save the CSV file
        """
        # TODO: Implement CSV saving logic
        pass


def generate_mock_survey_data(n_samples: int = 500, 
                             output_file: str = "data/health_survey.csv",
                             seed: Optional[int] = 42) -> pd.DataFrame:
    """
    Generate mock survey data for health habits analysis.
    
    Creates a synthetic dataset with realistic correlations between variables,
    particularly for mental health scores.
    
    Args:
        n_samples (int): Number of individuals to generate (default: 500)
        output_file (str): Path to save the generated CSV file
        seed (Optional[int]): Random seed for reproducibility
        
    Returns:
        pd.DataFrame: Generated survey data with columns:
            - Age: integer from 18 to 65
            - Gender: 'Male', 'Female', or 'Other'
            - HouseholdSize: integer from 1 to 6
            - EducationLevel: categorical ['Primary', 'Secondary', 'Tertiary', 'Postgraduate']
            - DailyScreenTime: float (1.0 to 10.0) in hours
            - PhysicalActivityHours: float (0.0 to 3.0) in hours
            - FamilyMealsPerWeek: integer (0 to 14)
            - SleepHours: float (4.0 to 10.0)
            - MentalHealthScore: integer (0 to 100), correlated with other variables
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Generate base demographic data
    data = {}
    
    # Age: integer from 18 to 65
    data['Age'] = np.random.randint(18, 66, n_samples)
    
    # Gender: 'Male', 'Female', or 'Other' with realistic distribution
    gender_probs = [0.48, 0.48, 0.04]  # Male, Female, Other
    data['Gender'] = np.random.choice(['Male', 'Female', 'Other'], 
                                    n_samples, p=gender_probs)
    
    # HouseholdSize: integer from 1 to 6
    data['HouseholdSize'] = np.random.randint(1, 7, n_samples)
    
    # EducationLevel: categorical with realistic distribution
    education_levels = ['Primary', 'Secondary', 'Tertiary', 'Postgraduate']
    education_probs = [0.15, 0.35, 0.35, 0.15]
    data['EducationLevel'] = np.random.choice(education_levels, 
                                            n_samples, p=education_probs)
    
    # DailyScreenTime: float (1.0 to 10.0) in hours
    # Slightly higher for younger people
    base_screen_time = np.random.uniform(1.0, 10.0, n_samples)
    age_factor = (66 - data['Age']) / 48  # Normalize age to 0-1, reverse for younger = higher
    data['DailyScreenTime'] = np.clip(base_screen_time + age_factor * 2, 1.0, 10.0)
    
    # PhysicalActivityHours: float (0.0 to 3.0) in hours
    # Slightly higher for younger people and males
    base_activity = np.random.uniform(0.0, 3.0, n_samples)
    age_factor_activity = (66 - data['Age']) / 48  # Younger = more active
    gender_factor = np.where(data['Gender'] == 'Male', 0.3, 0.0)
    data['PhysicalActivityHours'] = np.clip(base_activity + age_factor_activity * 0.5 + gender_factor, 0.0, 3.0)
    
    # FamilyMealsPerWeek: integer (0 to 14)
    # Correlated with household size
    base_meals = np.random.randint(0, 15, n_samples)
    household_factor = (data['HouseholdSize'] - 1) * 1.5  # Larger households eat together more
    data['FamilyMealsPerWeek'] = np.clip(base_meals + household_factor, 0, 14).astype(int)
    
    # SleepHours: float (4.0 to 10.0)
    # Slightly less for younger people (more screen time impact)
    base_sleep = np.random.uniform(4.0, 10.0, n_samples)
    screen_impact = (data['DailyScreenTime'] - 5.5) * 0.2  # More screen time = less sleep
    data['SleepHours'] = np.clip(base_sleep - screen_impact, 4.0, 10.0)
    
    # MentalHealthScore: integer (0 to 100)
    # Correlated negatively with screen time and positively with physical activity and sleep
    base_mental_health = np.random.uniform(30, 90, n_samples)
    
    # Screen time correlation (negative)
    screen_impact_mental = (data['DailyScreenTime'] - 5.5) * -3  # More screen = lower mental health
    
    # Physical activity correlation (positive)
    activity_impact = (data['PhysicalActivityHours'] - 1.5) * 8  # More activity = better mental health
    
    # Sleep correlation (positive)
    sleep_impact = (data['SleepHours'] - 7.0) * 5  # More sleep = better mental health
    
    # Family meals correlation (positive)
    meals_impact = (data['FamilyMealsPerWeek'] - 7) * 1.5  # More family meals = better mental health
    
    # Age correlation (slight negative for very young and very old)
    age_impact = -((data['Age'] - 40) / 25) ** 2 * 5  # Peak around 40
    
    data['MentalHealthScore'] = np.clip(
        base_mental_health + screen_impact_mental + activity_impact + 
        sleep_impact + meals_impact + age_impact, 0, 100
    ).astype(int)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    
    return df


def generate_sample_data(n_samples: int = 1000, 
                        output_file: str = "data/health_survey.csv",
                        seed: Optional[int] = 42) -> pd.DataFrame:
    """
    Generate sample health survey data.
    
    Args:
        n_samples (int): Number of survey responses to generate
        output_file (str): Path to save the generated data
        seed (Optional[int]): Random seed for reproducibility
        
    Returns:
        pd.DataFrame: Generated survey data
    """
    generator = HealthSurveyDataGenerator(seed=seed)
    data = generator.generate_survey_responses(n_samples)
    generator.save_to_csv(data, output_file)
    return data


def main():
    """Main function to generate mock survey data."""
    print("Generating mock health survey data...")
    
    # Generate 500 individuals as requested
    data = generate_mock_survey_data(n_samples=500, seed=42)
    
    print(f"Generated {len(data)} survey responses")
    print(f"Data saved to data/health_survey.csv")
    print("\nData summary:")
    print(data.describe())
    print(f"\nData types:")
    print(data.dtypes)
    print(f"\nFirst 5 rows:")
    print(data.head())


if __name__ == "__main__":
    main()
