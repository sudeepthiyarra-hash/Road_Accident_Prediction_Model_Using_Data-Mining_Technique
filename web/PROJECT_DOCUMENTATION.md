# Road Accident Prediction Model - Complete Project Documentation

## Project Overview

**Title**: A Road Accident Prediction Model Using Data Mining Techniques  
**Institution**: Sri Venkateswara Engineering College, Suryapet  
**Academic Year**: 2025-2026  
**Domain**: Data Science, Traffic Analysis, Machine Learning  

### Team Members
1. **P. Varshitha** (Roll No: 24635A0507)
2. **Y. Sudeepthi** (Roll No: 23631A05C3)
3. **G. Udaya Sri** (Roll No: 23631A05C9)
4. **G. Abhinav** (Roll No: 24635A0501)

### Faculty Mentor
**Mr. Ch. Suresh Kumar (M.tech)**  
*Department Head & Project Guide*

---

## Project Objectives

### Primary Objectives
- **Predictive Analysis**: To predict the probability of road accidents using historical accident data
- **Pattern Discovery**: Identify patterns and relationships between various accident factors
- **Risk Assessment**: Classify accident scenarios into high-risk and low-risk categories
- **Data Visualization**: Provide intuitive visual representations of accident patterns

### Secondary Objectives
- **Preventive Insights**: Help authorities take preventive measures based on data-driven insights
- **Policy Support**: Support better road safety planning and policy making
- **Factor Analysis**: Identify major contributing factors (weather, road type, over-speeding, etc.)
- **Infrastructure Planning**: Assist in better road design and traffic management

---

## Technology Stack

### Frontend Technologies
- **HTML5**: Semantic markup and structure
- **CSS3**: Modern styling with responsive design
- **JavaScript (ES6+)**: Interactive client-side functionality
- **Chart.js**: Data visualization (integrated)

### Backend Technologies
- **Python 3.10+**: Core programming language
- **Flask**: Web framework for API development
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations

### Machine Learning & Data Mining
- **Scikit-learn**: Machine learning algorithms
  - Support Vector Machine (SVM) for prediction
  - K-Means clustering for pattern discovery
- **Custom Apriori Algorithm**: Association rule mining
- **Joblib**: Model serialization and persistence

### Data Processing
- **CSV**: Data storage and exchange format
- **JSON**: API communication format
- **Label Encoding**: Categorical data preprocessing

---

## System Architecture

### Multi-Tab Web Interface
The application features a comprehensive dashboard with four main analysis modules:

#### 1. Association Rule Mining (Apriori Algorithm)
- **Purpose**: Discover relationships between accident factors
- **Input**: CSV dataset with adjustable support/confidence thresholds
- **Output**: Association rules with support and confidence metrics
- **Features**:
  - Dynamic parameter adjustment
  - Export functionality
  - High-risk rule filtering

#### 2. Risk Prediction (SVM Model)
- **Purpose**: Predict accident risk for specific scenarios
- **Input**: Real-time parameter selection (road type, weather, cause, etc.)
- **Output**: Risk classification (High/Low Risk) with confidence score
- **Features**:
  - Interactive form inputs
  - Real-time prediction
  - Confidence scoring

#### 3. Data Clustering (K-Means)
- **Purpose**: Group similar accidents for pattern identification
- **Input**: CSV dataset with configurable cluster count
- **Output**: Cluster analysis with characteristics
- **Features**:
  - Dynamic cluster configuration
  - Cluster profiling
  - Pattern identification

#### 4. Data Visualization
- **Purpose**: Visual representation of accident patterns
- **Input**: Sample or custom CSV data
- **Output**: Interactive charts and graphs
- **Features**:
  - Factor distribution charts
  - Risk level analysis
  - High-risk factor identification

---

## Key Features & Benefits

### Core Features
1. **Accident Data Analysis**: Comprehensive analysis of traffic accident data
2. **Data Pre-processing**: Automated cleaning and preparation
3. **Clustering**: Group similar accidents for pattern discovery
4. **Prediction Model**: Real-time risk assessment using trained SVM
5. **Association Rule Mining**: Discover hidden patterns using Apriori
6. **Risk Classification**: Automatic categorization into risk levels
7. **Visualization & Interpretation**: Interactive charts and insights

### Benefits for Stakeholders

#### Government & Transportation Departments
- **Preventive Measures**: Data-driven accident prevention strategies
- **Resource Allocation**: Optimal deployment of safety resources
- **Policy Making**: Evidence-based traffic safety policies

#### Road Safety Planning
- **Infrastructure Design**: Data-informed road and intersection design
- **Traffic Management**: Improved traffic flow and safety measures
- **Risk Hotspots**: Identification of high-risk locations and conditions

#### Automotive Industry
- **Safety Systems**: Development of better vehicle safety features
- **Driver Assistance**: Enhanced driver assistance systems
- **Risk Assessment**: Better understanding of accident scenarios

---

## Data Schema

### Required CSV Columns
```csv
road_type,weather,cause,light_condition,vehicle_type,severity,risk_label
```

### Column Descriptions
- **road_type**: Highway, Urban Road, Rural Road, Junction
- **weather**: Fine, Rainy, Foggy, Cloudy
- **cause**: Over-speeding, Distracted Driving, Poor Road Condition, Signal Violation
- **light_condition**: Day, Night
- **vehicle_type**: Car, Bike, Truck, Bus
- **severity**: Minor, Major, Fatal
- **risk_label**: Low Risk, High Risk (target variable)

---

## Installation & Setup

### Prerequisites
- Python 3.10 or newer
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Required Python Packages
```bash
pip install flask pandas numpy scikit-learn joblib matplotlib
```

### Project Structure
```
project_test/
├── web/                          # Web application
│   ├── app.py                    # Flask backend server
│   ├── index.html                # Frontend interface
│   ├── main.js                   # JavaScript functionality
│   ├── style.css                 # Styling and responsive design
│   ├── uploads/                  # Temporary file storage
│   └── README.md                # Web app documentation
└── Project/Code Files/           # Analysis scripts
    ├── apriori_rules.py          # Association rule mining
    ├── train_model.py            # SVM model training
    ├── predict_accident_risk.py  # Individual prediction
    ├── generate_sample_data.py    # Sample data generation
    ├── data/sample_accidents.csv # Sample dataset
    ├── models/                   # Trained models
    └── outputs/                  # Analysis results
```

### Running the Application

1. **Start the Web Server**:
   ```bash
   cd web
   python app.py
   ```

2. **Access the Application**:
   - Open browser to: http://127.0.0.1:5000
   - Or use the provided browser preview

3. **Train the Model** (if not already trained):
   ```bash
   cd "Project/Code Files"
   python train_model.py
   ```

---

## Usage Guide

### Association Rule Mining
1. Navigate to "Association Rules" tab
2. Upload CSV file with accident data
3. Adjust support (0.01-1.0) and confidence (0.01-1.0) thresholds
4. Click "Analyze Association Rules"
5. View results, export rules, or filter high-risk patterns

### Risk Prediction
1. Navigate to "Risk Prediction" tab
2. Select scenario parameters from dropdowns
3. Click "Predict Risk"
4. View prediction results with confidence scores

### Data Clustering
1. Navigate to "Data Clustering" tab
2. Upload CSV file
3. Set number of clusters (2-10)
4. Click "Perform Clustering"
5. Analyze cluster characteristics

### Data Visualization
1. Navigate to "Data Visualization" tab
2. Click "Load Sample Data Visualizations" for demo
3. Or upload custom data for analysis
4. Explore factor distributions and risk patterns

---

## Model Performance

### SVM Classifier Metrics
- **Accuracy**: 62.29%
- **Model**: Support Vector Machine with RBF kernel
- **Features**: 5 categorical variables (road_type, weather, cause, light_condition, vehicle_type)
- **Target**: Binary classification (High Risk vs Low Risk)

### Association Rule Mining
- **Algorithm**: Custom Apriori implementation
- **Default Parameters**: Support=0.08, Confidence=0.65
- **Output Format**: Antecedent → Consequent (Support, Confidence)

### Clustering Analysis
- **Algorithm**: K-Means with random_state=42
- **Input**: Encoded categorical variables
- **Output**: Cluster profiles with dominant characteristics

---

## Future Enhancements

### Planned Improvements
1. **Real-time Data Integration**: Live traffic and weather data feeds
2. **Geospatial Analysis**: Map-based visualization of accident hotspots
3. **Advanced ML Models**: Deep learning and ensemble methods
4. **Mobile Application**: Native mobile app for field use
5. **API Integration**: Government traffic system integration
6. **Multi-language Support**: Regional language support

### Technical Enhancements
- **Database Integration**: MySQL/PostgreSQL for large-scale data
- **Cloud Deployment**: AWS/Azure cloud hosting
- **Microservices Architecture**: Scalable service-oriented design
- **Real-time Analytics**: Stream processing for live predictions

---

## Ethical Considerations

### Data Privacy
- Anonymization of personal information
- Secure data storage and transmission
- Compliance with data protection regulations

### Bias Mitigation
- Regular model audits for fairness
- Diverse training data representation
- Transparent model decision-making

### Social Impact
- Focus on accident prevention, not blame assignment
- Equitable resource allocation recommendations
- Consideration of socioeconomic factors in safety planning

---

## Contact Information

**Project Team**: Sri Venkateswara Engineering College  
**Location**: 2-1-170/2/18, NH-65, Amaravadi Nagar, Suryapet-508213, Telangana  
**Department**: Computer Science and Engineering  
**Academic Year**: 2025-2026  

---

*This project represents a comprehensive approach to traffic safety using data mining and machine learning techniques, aimed at reducing accident rates and improving road safety through data-driven insights.*
