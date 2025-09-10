# 🏥 Healthy Habits Dashboard

An interactive Streamlit web application for analyzing health habits survey data, designed to provide insights into lifestyle patterns and their impact on mental health and overall well-being.

## 📋 Project Overview

The **Healthy Habits Dashboard** is a comprehensive data analysis tool that explores the relationship between lifestyle factors and health outcomes. Built with public health research in mind, this dashboard helps researchers, healthcare professionals, and policymakers understand how daily habits influence mental health and overall wellness.

### 🎯 Key Objectives

- **Identify Health Patterns**: Discover correlations between lifestyle factors and mental health outcomes
- **Demographic Analysis**: Explore how health habits vary across different population groups
- **Evidence-Based Insights**: Provide data-driven recommendations for health interventions
- **Accessible Research**: Make health data analysis accessible through an intuitive web interface

## ✨ Features

### 🔍 **Interactive Filtering**
- **Age Range Slider**: Filter data by age groups (18-65 years)
- **Gender Multi-Select**: Analyze patterns by gender (Male, Female, Other)
- **Education Level Filter**: Compare health habits across education levels
- **Real-time Updates**: All visualizations update instantly with filter changes

### 📊 **Comprehensive Visualizations**
- **Data Preview**: Interactive table with filtered survey responses
- **Summary Statistics**: Key metrics including averages and distributions
- **Demographic Charts**: Bar charts showing gender and education distributions
- **Correlation Analysis**: Mental health correlations with lifestyle factors
- **EDA Visualizations**: Static charts from exploratory data analysis

### 🎯 **Advanced Analytics**
- **Cluster Analysis**: KMeans clustering to identify lifestyle patterns
- **Personalized Recommendations**: Tailored health advice for each cluster
- **Lifestyle Interpretations**: Clear descriptions of health behavior patterns
- **Performance Insights**: Identification of best and worst performing groups

## 🚀 Quick Start

### Prerequisites
- **Python 3.10+**
- **pip** (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd health_habits
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate sample data** (if needed)
   ```bash
   python utils/data_generator.py
   ```

4. **Launch the dashboard**
   ```bash
   streamlit run dashboard/app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 📱 Screenshots

*Note: Screenshots of the dashboard interface would be displayed here, showing:*
- *Main dashboard with sidebar filters*
- *Interactive data tables and visualizations*
- *Cluster analysis results with recommendations*
- *EDA visualization gallery*

## 📊 Data Structure

The health survey dataset includes **500 individuals** with the following attributes:

### Demographics
- **Age**: 18-65 years
- **Gender**: Male, Female, Other
- **Household Size**: 1-6 people
- **Education Level**: Primary, Secondary, Tertiary, Postgraduate

### Health Metrics
- **Daily Screen Time**: 1-10 hours
- **Physical Activity**: 0-3 hours per day
- **Family Meals**: 0-14 meals per week
- **Sleep Duration**: 4-10 hours per night
- **Mental Health Score**: 0-100 scale

## 🛠️ Technical Requirements

### Core Dependencies
- **Python 3.10+**
- **pandas** (≥1.5.0) - Data manipulation
- **numpy** (≥1.21.0) - Numerical computing
- **streamlit** (≥1.20.0) - Web application framework
- **scikit-learn** (≥1.1.0) - Machine learning (KMeans clustering)
- **matplotlib** (≥3.5.0) - Plotting library
- **seaborn** (≥0.11.0) - Statistical visualization
- **plotly** (≥5.0.0) - Interactive visualizations

### Development Tools
- **pytest** - Unit testing framework
- **jupyter** - Interactive development (optional)

## 📁 Project Structure

```
health_habits/
├── 📊 dashboard/
│   └── app.py                     # Main Streamlit application
├── 📈 analysis/
│   ├── eda.py                     # Exploratory data analysis
│   └── *.png                      # Generated visualization images
├── 🗃️ data/
│   └── health_survey.csv          # Survey dataset
├── 🔧 utils/
│   └── data_generator.py          # Mock data generation
├── 🧪 tests/
│   └── test_data_generator.py     # Unit tests
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🔬 Research Applications

### Public Health Research
- **Lifestyle Intervention Studies**: Identify target populations for health programs
- **Mental Health Correlations**: Understand factors affecting mental wellness
- **Demographic Health Disparities**: Analyze health patterns across population groups

### Healthcare Analytics
- **Patient Segmentation**: Group patients by lifestyle patterns for targeted care
- **Risk Assessment**: Identify individuals at risk for poor health outcomes
- **Treatment Planning**: Develop personalized health recommendations

## 🎓 Usage Examples

### For Researchers
```python
# Generate custom datasets for research
python utils/data_generator.py --samples 1000 --output research_data.csv

# Perform comprehensive EDA
python analysis/eda.py
```

### For Healthcare Professionals
- Use the dashboard to explore patient population characteristics
- Identify lifestyle clusters for targeted intervention programs
- Generate evidence-based health recommendations

## 🤝 Contributing

We welcome contributions to improve the Healthy Habits Dashboard:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/new-analysis`
3. **Make your changes** and add tests
4. **Submit a pull request** with a clear description

### Development Guidelines
- Follow PEP 8 style guidelines
- Include type hints and docstrings
- Write unit tests for new functionality
- Update documentation for new features

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Arshin Sikka**  

---

