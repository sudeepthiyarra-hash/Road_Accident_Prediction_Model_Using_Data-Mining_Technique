# Apriori Rule Mining for Accident Data

A web application that applies the Apriori algorithm to discover association rules in traffic accident data.

## Features

- **Upload CSV Files**: Upload accident data in CSV format
- **Adjustable Parameters**: Customize minimum support and confidence thresholds
- **Real-time Analysis**: Get instant association rule mining results
- **Interactive Results**: View discovered rules in a clean, organized table

## Project Structure

```
web/
├── app.py              # Flask backend server
├── index.html          # Frontend HTML interface
├── main.js             # JavaScript for API communication
├── style.css           # Styling for the web interface
├── uploads/            # Temporary file upload directory
└── README.md           # This file

../Project/Code Files/
├── apriori_rules.py    # Core Apriori algorithm implementation
├── data/
│   └── sample_accidents.csv  # Sample dataset for testing
└── outputs/            # Generated association rule files
```

## Requirements

- Python 3.7+
- Flask
- Pandas
- Modern web browser

## Installation

1. Install required Python packages:
```bash
pip install flask pandas
```

2. Navigate to the web directory:
```bash
cd web
```

3. Start the Flask server:
```bash
python app.py
```

4. Open your browser and go to `http://localhost:5000`

## Usage

1. **Upload Data**: Click "Choose File" and select a CSV file with accident data
2. **Set Parameters**: Adjust minimum support (0.01-1.0) and confidence (0.01-1.0) thresholds
3. **Analyze**: Click "Upload & Analyze" to process the data
4. **View Results**: Association rules will appear in the results table

## CSV Data Format

The uploaded CSV should contain the following columns:
- `road_type`: Type of road (Highway, Urban Road, Rural Road, Junction)
- `weather`: Weather conditions (Fine, Rainy, Cloudy, Foggy)
- `cause`: Accident cause (Over-speeding, Distracted Driving, Poor Road Condition, Signal Violation)
- `light_condition`: Light conditions (Day, Night)
- `vehicle_type`: Vehicle type (Car, Bike, Truck, Bus)
- `severity`: Accident severity (Minor, Major, Fatal)
- `risk_label`: Risk classification (Low Risk, High Risk)

## API Endpoints

- `GET /`: Health check endpoint
- `POST /analyze`: Main analysis endpoint
  - Parameters: 
    - `file`: CSV file upload
    - `min_support`: Minimum support threshold (default: 0.08)
    - `min_confidence`: Minimum confidence threshold (default: 0.65)
  - Returns: JSON object with association rules

## Association Rules

The application generates rules in the format:
- **Antecedent**: The condition (e.g., "weather=Rainy")
- **Consequent**: The result (e.g., "risk_label=High Risk")
- **Support**: Frequency of the rule in the dataset
- **Confidence**: Reliability of the rule

## Example Results

```
weather=Rainy → risk_label=High Risk
Support: 0.1529, Confidence: 0.6730

cause=Over-speeding → light_condition=Day
Support: 0.1886, Confidence: 0.6804
```

## Testing

A sample dataset is included at `../Project/Code Files/data/sample_accidents.csv` for testing purposes.

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Algorithm**: Apriori Association Rule Mining
- **Data Processing**: Pandas
