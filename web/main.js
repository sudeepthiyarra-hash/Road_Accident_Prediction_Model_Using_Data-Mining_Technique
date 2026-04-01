// Main JavaScript for Road Accident Prediction Model
// Handles all analysis tabs and interactions

// Tab Navigation
document.addEventListener('DOMContentLoaded', function() {
    const tabButtons = document.querySelectorAll('.tab-button');
    const tabContents = document.querySelectorAll('.tab-content');

    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const tabName = button.getAttribute('data-tab');
            
            // Remove active class from all tabs and contents
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));
            
            // Add active class to clicked tab and corresponding content
            button.classList.add('active');
            document.getElementById(tabName).classList.add('active');
        });
    });

    // Initialize all form handlers
    initializeAssociationRules();
    initializeRiskPrediction();
    initializeClustering();
    initializeVisualization();
});

// Association Rules Tab
function initializeAssociationRules() {
    const uploadForm = document.getElementById('upload-form');
    if (!uploadForm) return;

    uploadForm.addEventListener('submit', function(e) {
        e.preventDefault();
        const fileInput = document.getElementById('csvFile');
        const file = fileInput.files[0];
        if (!file) {
            alert('Please select a CSV file to analyze.');
            return;
        }

        const formData = new FormData();
        formData.append('file', file);
        
        const minSupport = document.getElementById('min_support')?.value || 0.08;
        const minConfidence = document.getElementById('min_confidence')?.value || 0.65;
        formData.append('min_support', minSupport);
        formData.append('min_confidence', minConfidence);

        // Show loading state
        const tbody = document.querySelector('#rules-table tbody');
        tbody.innerHTML = '<tr><td colspan="4" style="text-align: center; padding: 20px;">Processing association rules...</td></tr>';

        // Send to backend
        fetch('/analyze', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                tbody.innerHTML = `<tr><td colspan="4" style="color: red; text-align: center;">Error: ${data.error}</td></tr>`;
            } else {
                displayAssociationRules(data.rules);
            }
        })
        .catch(error => {
            tbody.innerHTML = `<tr><td colspan="4" style="color: red; text-align: center;">Error: ${error.message}</td></tr>`;
        });
    });

    // Export rules functionality
    const exportBtn = document.getElementById('export-rules');
    if (exportBtn) {
        exportBtn.addEventListener('click', exportRules);
    }

    // Filter high-risk rules
    const filterBtn = document.getElementById('filter-high-risk');
    if (filterBtn) {
        filterBtn.addEventListener('click', filterHighRiskRules);
    }
}

function displayAssociationRules(rules) {
    const tbody = document.querySelector('#rules-table tbody');
    if (!rules || rules.length === 0) {
        tbody.innerHTML = '<tr><td colspan="4" style="text-align: center;">No rules found with the given parameters.</td></tr>';
        return;
    }
    
    tbody.innerHTML = rules.map(rule => {
        const riskClass = rule.consequent.includes('High Risk') ? 'high-risk' : 
                         rule.consequent.includes('Low Risk') ? 'low-risk' : '';
        return `<tr class="${riskClass}">
            <td>${rule.antecedent}</td>
            <td>${rule.consequent}</td>
            <td>${rule.support.toFixed(4)}</td>
            <td>${rule.confidence.toFixed(4)}</td>
        </tr>`;
    }).join('');
}

function exportRules() {
    const table = document.getElementById('rules-table');
    let csv = 'Antecedent,Consequent,Support,Confidence\n';
    
    const rows = table.querySelectorAll('tbody tr');
    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        if (cells.length === 4) {
            csv += `"${cells[0].textContent}","${cells[1].textContent}",${cells[2].textContent},${cells[3].textContent}\n`;
        }
    });

    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'association_rules.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

function filterHighRiskRules() {
    const rows = document.querySelectorAll('#rules-table tbody tr');
    rows.forEach(row => {
        const consequent = row.cells[1].textContent;
        row.style.display = consequent.includes('High Risk') ? '' : 'none';
    });
}

// Risk Prediction Tab
function initializeRiskPrediction() {
    const predictionForm = document.getElementById('prediction-form');
    if (!predictionForm) return;

    predictionForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const predictionData = {
            road_type: document.getElementById('pred_road_type').value,
            weather: document.getElementById('pred_weather').value,
            cause: document.getElementById('pred_cause').value,
            light_condition: document.getElementById('pred_light').value,
            vehicle_type: document.getElementById('pred_vehicle').value
        };

        const outputDiv = document.getElementById('risk-output');
        outputDiv.innerHTML = '<div style="text-align: center; padding: 20px;">Analyzing risk factors...</div>';

        fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(predictionData)
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                outputDiv.innerHTML = `<div style="color: red;">Error: ${data.error}</div>`;
            } else {
                displayPredictionResult(data);
            }
        })
        .catch(error => {
            outputDiv.innerHTML = `<div style="color: red;">Error: ${error.message}</div>`;
        });
    });
}

function displayPredictionResult(data) {
    const outputDiv = document.getElementById('risk-output');
    const riskClass = data.prediction === 'High Risk' ? 'high-risk' : 'low-risk';
    
    outputDiv.innerHTML = `
        <div class="prediction-result ${riskClass}">
            <h4>Predicted Risk Level: <strong>${data.prediction}</strong></h4>
            <div class="risk-details">
                <p><strong>Input Conditions:</strong></p>
                <ul>
                    <li>Road Type: ${data.input.road_type}</li>
                    <li>Weather: ${data.input.weather}</li>
                    <li>Cause: ${data.input.cause}</li>
                    <li>Light Condition: ${data.input.light_condition}</li>
                    <li>Vehicle Type: ${data.input.vehicle_type}</li>
                </ul>
                ${data.confidence ? `<p><strong>Confidence:</strong> ${(data.confidence * 100).toFixed(1)}%</p>` : ''}
            </div>
        </div>
    `;
}

// Clustering Tab
function initializeClustering() {
    const clusteringForm = document.getElementById('clustering-form');
    if (!clusteringForm) return;

    clusteringForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const fileInput = document.getElementById('clusterFile');
        const file = fileInput.files[0];
        if (!file) {
            alert('Please select a CSV file for clustering.');
            return;
        }

        const nClusters = document.getElementById('n_clusters').value;
        const formData = new FormData();
        formData.append('file', file);
        formData.append('n_clusters', nClusters);

        const outputDiv = document.getElementById('cluster-output');
        outputDiv.innerHTML = '<div style="text-align: center; padding: 20px;">Performing clustering analysis...</div>';

        fetch('/cluster', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                outputDiv.innerHTML = `<div style="color: red;">Error: ${data.error}</div>`;
            } else {
                displayClusteringResults(data);
            }
        })
        .catch(error => {
            outputDiv.innerHTML = `<div style="color: red;">Error: ${error.message}</div>`;
        });
    });
}

function displayClusteringResults(data) {
    const outputDiv = document.getElementById('cluster-output');
    
    let html = '<div class="clustering-results">';
    html += `<h4>Clustering Analysis Results (${data.n_clusters} clusters)</h4>`;
    
    if (data.clusters) {
        data.clusters.forEach((cluster, index) => {
            html += `
                <div class="cluster-info">
                    <h5>Cluster ${index + 1}</h5>
                    <p><strong>Size:</strong> ${cluster.size} accidents</p>
                    <p><strong>Characteristics:</strong></p>
                    <ul>
                        ${cluster.characteristics.map(char => `<li>${char}</li>`).join('')}
                    </ul>
                </div>
            `;
        });
    }
    
    html += '</div>';
    outputDiv.innerHTML = html;
}

// Visualization Tab
function initializeVisualization() {
    const loadSampleBtn = document.getElementById('load-sample-viz');
    const uploadDataBtn = document.getElementById('upload-data-viz');

    if (loadSampleBtn) {
        loadSampleBtn.addEventListener('click', loadSampleVisualizations);
    }

    if (uploadDataBtn) {
        uploadDataBtn.addEventListener('click', uploadDataForVisualization);
    }
}

function loadSampleVisualizations() {
    const factorCharts = document.getElementById('factor-charts');
    const riskCharts = document.getElementById('risk-charts');

    // Show loading state
    factorCharts.innerHTML = '<div style="text-align: center; padding: 20px;">Loading visualizations...</div>';
    riskCharts.innerHTML = '<div style="text-align: center; padding: 20px;">Loading risk analysis...</div>';

    fetch('/visualizations/sample')
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                factorCharts.innerHTML = `<div style="color: red;">Error: ${data.error}</div>`;
                riskCharts.innerHTML = '';
            } else {
                displayVisualizations(data);
            }
        })
        .catch(error => {
            factorCharts.innerHTML = `<div style="color: red;">Error: ${error.message}</div>`;
            riskCharts.innerHTML = '';
        });
}

function displayVisualizations(data) {
    const factorCharts = document.getElementById('factor-charts');
    const riskCharts = document.getElementById('risk-charts');

    // Display factor distribution charts
    if (data.factor_distribution) {
        let factorHtml = '<div class="chart-grid">';
        Object.entries(data.factor_distribution).forEach(([factor, distribution]) => {
            factorHtml += `
                <div class="chart-item">
                    <h4>${factor.replace('_', ' ').toUpperCase()}</h4>
                    <div class="bar-chart">
                        ${Object.entries(distribution).map(([key, value]) => `
                            <div class="bar-item">
                                <span class="bar-label">${key}</span>
                                <div class="bar">
                                    <div class="bar-fill" style="width: ${value}%"></div>
                                </div>
                                <span class="bar-value">${value}%</span>
                            </div>
                        `).join('')}
                    </div>
                </div>
            `;
        });
        factorHtml += '</div>';
        factorCharts.innerHTML = factorHtml;
    }

    // Display risk analysis charts
    if (data.risk_analysis) {
        let riskHtml = '<div class="risk-analysis-grid">';
        riskHtml += `
            <div class="risk-summary">
                <h4>Risk Level Distribution</h4>
                <div class="risk-chart">
                    ${Object.entries(data.risk_analysis.risk_distribution).map(([risk, percentage]) => `
                        <div class="risk-item ${risk.toLowerCase().replace(' ', '-')}">
                            <span class="risk-label">${risk}</span>
                            <span class="risk-percentage">${percentage}%</span>
                        </div>
                    `).join('')}
                </div>
            </div>
        `;
        
        if (data.risk_analysis.high_risk_factors) {
            riskHtml += `
                <div class="high-risk-factors">
                    <h4>High Risk Factors</h4>
                    <ul>
                        ${data.risk_analysis.high_risk_factors.map(factor => `<li>${factor}</li>`).join('')}
                    </ul>
                </div>
            `;
        }
        
        riskHtml += '</div>';
        riskCharts.innerHTML = riskHtml;
    }
}

function uploadDataForVisualization() {
    const input = document.createElement('input');
    input.type = 'file';
    input.accept = '.csv';
    input.onchange = function(e) {
        const file = e.target.files[0];
        if (file) {
            const formData = new FormData();
            formData.append('file', file);
            
            // Process uploaded data for visualization
            fetch('/visualizations/upload', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    alert('Error: ' + data.error);
                } else {
                    displayVisualizations(data);
                }
            })
            .catch(error => {
                alert('Error: ' + error.message);
            });
        }
    };
    input.click();
}
