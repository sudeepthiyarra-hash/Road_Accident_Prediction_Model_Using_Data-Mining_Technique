from flask import Flask, request, jsonify, send_from_directory
import pandas as pd
import subprocess
import os
import sys
from pathlib import Path
import joblib
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import LabelEncoder
import json

app = Flask(__name__)
UPLOAD_FOLDER = Path(__file__).resolve().parent / 'uploads'
OUTPUTS_FOLDER = Path(__file__).resolve().parent.parent / 'Project' / 'Code Files' / 'outputs'
UPLOAD_FOLDER.mkdir(exist_ok=True)

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['file']
    min_support = float(request.form.get('min_support', 0.08))
    min_confidence = float(request.form.get('min_confidence', 0.65))
    csv_path = UPLOAD_FOLDER / file.filename
    file.save(csv_path)

    # Call the apriori_rules.py script with new params
    result = subprocess.run([
        'python', str(Path(__file__).resolve().parent.parent / 'Project' / 'Code Files' / 'apriori_rules.py'),
        '--data', str(csv_path),
        '--min_support', str(min_support),
        '--min_confidence', str(min_confidence)
    ], capture_output=True, text=True)

    # Read the output CSV
    rules_path = OUTPUTS_FOLDER / 'association_rules.csv'
    if not rules_path.exists():
        return jsonify({'error': 'No rules generated.'}), 500
    df = pd.read_csv(rules_path)
    rules = df.to_dict(orient='records')
    return jsonify({'rules': rules})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Load the trained model
        model_path = Path(__file__).resolve().parent.parent / 'Project' / 'Code Files' / 'models' / 'svm_accident_model.pkl'
        if not model_path.exists():
            return jsonify({'error': 'Model not found. Please train the model first.'}), 404
        
        model = joblib.load(model_path)
        
        # Prepare input data
        input_data = pd.DataFrame([{
            'road_type': data['road_type'],
            'weather': data['weather'],
            'cause': data['cause'],
            'light_condition': data['light_condition'],
            'vehicle_type': data['vehicle_type']
        }])
        
        # Make prediction
        prediction = model.predict(input_data)[0]
        
        # Get prediction probability if available
        confidence = None
        if hasattr(model, 'predict_proba'):
            proba = model.predict_proba(input_data)[0]
            confidence = max(proba)
        
        return jsonify({
            'prediction': prediction,
            'confidence': confidence,
            'input': data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/cluster', methods=['POST'])
def cluster():
    try:
        file = request.files['file']
        n_clusters = int(request.form.get('n_clusters', 3))
        csv_path = UPLOAD_FOLDER / file.filename
        file.save(csv_path)
        
        # Read and prepare data
        df = pd.read_csv(csv_path)
        
        # Select relevant columns for clustering
        cluster_columns = ['road_type', 'weather', 'cause', 'light_condition', 'vehicle_type']
        df_cluster = df[cluster_columns].copy()
        
        # Encode categorical variables
        label_encoders = {}
        for column in cluster_columns:
            le = LabelEncoder()
            df_cluster[column] = le.fit_transform(df_cluster[column])
            label_encoders[column] = le
        
        # Perform K-means clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        cluster_labels = kmeans.fit_predict(df_cluster)
        
        # Add cluster labels to original data
        df['cluster'] = cluster_labels
        
        # Analyze clusters
        clusters = []
        for i in range(n_clusters):
            cluster_data = df[df['cluster'] == i]
            characteristics = []
            
            for column in cluster_columns:
                most_common = cluster_data[column].mode()[0]
                percentage = (cluster_data[column] == most_common).mean() * 100
                characteristics.append(f"{most_common} ({percentage:.1f}%)")
            
            clusters.append({
                'size': len(cluster_data),
                'characteristics': characteristics
            })
        
        return jsonify({
            'n_clusters': n_clusters,
            'clusters': clusters
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/visualizations/sample', methods=['GET'])
def get_sample_visualizations():
    try:
        # Load sample data
        sample_data_path = Path(__file__).resolve().parent.parent / 'Project' / 'Code Files' / 'data' / 'sample_accidents.csv'
        df = pd.read_csv(sample_data_path)
        
        # Generate factor distribution
        factor_distribution = {}
        categorical_columns = ['road_type', 'weather', 'cause', 'light_condition', 'vehicle_type', 'risk_label']
        
        for column in categorical_columns:
            counts = df[column].value_counts()
            total = counts.sum()
            factor_distribution[column] = (counts / total * 100).round(1).to_dict()
        
        # Generate risk analysis
        risk_distribution = df['risk_label'].value_counts()
        risk_total = risk_distribution.sum()
        risk_analysis = {
            'risk_distribution': (risk_distribution / risk_total * 100).round(1).to_dict(),
            'high_risk_factors': []
        }
        
        # Identify high-risk factors
        high_risk_data = df[df['risk_label'] == 'High Risk']
        for column in ['road_type', 'weather', 'cause', 'vehicle_type']:
            if column in high_risk_data.columns:
                high_risk_factor = high_risk_data[column].mode()[0]
                risk_analysis['high_risk_factors'].append(f"{high_risk_factor} ({column})")
        
        return jsonify({
            'factor_distribution': factor_distribution,
            'risk_analysis': risk_analysis
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/visualizations/upload', methods=['POST'])
def upload_visualizations():
    try:
        file = request.files['file']
        csv_path = UPLOAD_FOLDER / file.filename
        file.save(csv_path)
        
        # Process uploaded data similar to sample data
        df = pd.read_csv(csv_path)
        
        # Generate factor distribution
        factor_distribution = {}
        categorical_columns = ['road_type', 'weather', 'cause', 'light_condition', 'vehicle_type']
        
        # Add risk_label if it exists
        if 'risk_label' in df.columns:
            categorical_columns.append('risk_label')
        
        for column in categorical_columns:
            if column in df.columns:
                counts = df[column].value_counts()
                total = counts.sum()
                factor_distribution[column] = (counts / total * 100).round(1).to_dict()
        
        # Generate risk analysis if risk_label exists
        risk_analysis = None
        if 'risk_label' in df.columns:
            risk_distribution = df['risk_label'].value_counts()
            risk_total = risk_distribution.sum()
            risk_analysis = {
                'risk_distribution': (risk_distribution / risk_total * 100).round(1).to_dict(),
                'high_risk_factors': []
            }
            
            # Identify high-risk factors
            high_risk_data = df[df['risk_label'] == 'High Risk']
            for column in ['road_type', 'weather', 'cause', 'vehicle_type']:
                if column in high_risk_data.columns:
                    high_risk_factor = high_risk_data[column].mode()[0]
                    risk_analysis['high_risk_factors'].append(f"{high_risk_factor} ({column})")
        
        return jsonify({
            'factor_distribution': factor_distribution,
            'risk_analysis': risk_analysis
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    app.run(debug=True)