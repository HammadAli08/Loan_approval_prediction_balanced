import sys
import os
import pandas as pd
from src.Exception import CustomException
import numpy as np
import dill
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score
import pickle

def save_object(file_path, obj):
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'wb') as file_obj:
            dill.dump(obj, file_obj)
    except Exception as e:
        raise CustomException(e, sys)

# Model Evaluation function
def evaluate_models(X_train, y_train, X_test, y_test, models):
    try:
        report = {}

        for model_name, model in models.items():
            try:
                # Train model directly without GridSearchCV for simplicity
                model.fit(X_train, y_train)

                y_test_pred = model.predict(X_test)
                test_model_score = accuracy_score(y_test, y_test_pred)

                report[model_name] = test_model_score
            except Exception as e:
                print(f"Error training {model_name}: {e}")
                continue

        return report

    except Exception as e:
        raise CustomException(e, sys)
    
def load_object(file_path):
    try:
        with open(file_path, "rb") as file_obj:
            return dill.load(file_obj)

    except Exception as e:
        raise CustomException(e, sys)