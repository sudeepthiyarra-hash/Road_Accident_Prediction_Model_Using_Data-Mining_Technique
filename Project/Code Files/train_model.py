from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data' / 'sample_accidents.csv'
MODELS = BASE / 'models'
OUTPUTS = BASE / 'outputs'
MODELS.mkdir(exist_ok=True)
OUTPUTS.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(DATA)
    X = df[['road_type','weather','cause','light_condition','vehicle_type']]
    y = df['risk_label']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    preprocessor = ColumnTransformer(
        transformers=[('cat', OneHotEncoder(handle_unknown='ignore'), X.columns)]
    )

    model = Pipeline([
        ('preprocessor', preprocessor),
        ('classifier', SVC(kernel='rbf', C=2.0, gamma='scale'))
    ])

    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    acc = accuracy_score(y_test, preds)
    report = classification_report(y_test, preds)
    cm = confusion_matrix(y_test, preds, labels=['Low Risk','High Risk'])

    joblib.dump(model, MODELS / 'svm_accident_model.pkl')

    with open(OUTPUTS / 'evaluation_report.txt', 'w', encoding='utf-8') as f:
        f.write(f'Accuracy: {acc:.4f}\n\n')
        f.write('Classification Report\n')
        f.write(report)
        f.write('\nConfusion Matrix (rows=true, cols=predicted)\n')
        f.write(str(cm))

    # confusion matrix plot
    fig, ax = plt.subplots(figsize=(6,4.5))
    im = ax.imshow(cm)
    ax.set_xticks([0,1], labels=['Low Risk','High Risk'])
    ax.set_yticks([0,1], labels=['Low Risk','High Risk'])
    ax.set_xlabel('Predicted label')
    ax.set_ylabel('True label')
    ax.set_title('Confusion Matrix - SVM')
    for i in range(2):
        for j in range(2):
            ax.text(j, i, int(cm[i,j]), ha='center', va='center')
    fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(OUTPUTS / 'confusion_matrix.png', dpi=180)
    plt.close(fig)

    # class distribution
    counts = df['risk_label'].value_counts().reindex(['Low Risk','High Risk'])
    fig, ax = plt.subplots(figsize=(6,4.5))
    counts.plot(kind='bar', ax=ax)
    ax.set_title('Risk Label Distribution')
    ax.set_xlabel('Class')
    ax.set_ylabel('Count')
    for p in ax.patches:
        ax.annotate(str(int(p.get_height())), (p.get_x() + p.get_width() / 2, p.get_height()),
                    ha='center', va='bottom')
    fig.tight_layout()
    fig.savefig(OUTPUTS / 'class_distribution.png', dpi=180)
    plt.close(fig)

    print(f'Model training completed. Accuracy: {acc:.4f}')
    print('Files saved:')
    print(MODELS / 'svm_accident_model.pkl')
    print(OUTPUTS / 'evaluation_report.txt')
    print(OUTPUTS / 'confusion_matrix.png')
    print(OUTPUTS / 'class_distribution.png')


if __name__ == '__main__':
    main()
