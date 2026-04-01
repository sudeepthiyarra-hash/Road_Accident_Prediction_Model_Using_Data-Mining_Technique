Road Accident Prediction Model Using Data Mining Techniques

Files included:
- generate_sample_data.py        -> creates a demo accident dataset
- train_model.py                 -> trains an SVM classifier and saves evaluation outputs
- apriori_rules.py               -> generates Apriori-style association rules using categorical pairs
- predict_accident_risk.py       -> loads the trained model and predicts a new case
- data/sample_accidents.csv      -> demo dataset created for this submission
- outputs/                       -> charts, evaluation text, rule files
- models/                        -> trained model file

Recommended place to run:
1. VS Code terminal
2. Command Prompt / PowerShell
3. PyCharm terminal
4. Jupyter Notebook (run scripts one by one)

Python version:
- Python 3.10 or newer recommended

Commands:
1) python generate_sample_data.py
2) python train_model.py
3) python apriori_rules.py
4) python predict_accident_risk.py

If needed, install packages with:
python -m pip install -r requirements.txt
