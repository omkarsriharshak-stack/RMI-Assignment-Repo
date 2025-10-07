import pandas as pd
import random

def predict_salary_of_job(data_df: pd.DataFrame) -> float:
    """
    Mock salary prediction function.
    In a real project, this would call a trained ML model (e.g., Vertex AI endpoint).
    For the assignment, we simulate by taking mean salary + random noise.
    """
    if data_df.empty:
        return None

    base = data_df['normalized_salary'].mean() if 'normalized_salary' in data_df.columns else 50000
    noise = random.uniform(-0.05, 0.05)  
    return round(base * (1 + noise), 2)