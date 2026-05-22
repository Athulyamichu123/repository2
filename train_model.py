import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

data = {
    'age': [25, 40, 19, 30, 60, 22, 45, 18],
    'income': [100000, 500000, 20000, 150000, 800000, 700000, 10000, 250000],
    'salary': [20000, 40000, 0, 25000, 90000, 50000, 0, 15000],
    'occupation': [0, 1, 2, 0, 1, 3, 2, 0],
    'min_age': [18, 35, 18, 25, 30, 21, 18, 20],
    'max_income': [200000, 600000, 50000, 300000, 200000, 100000, 30000, 150000],
    'category': [0, 1, 2, 0, 1, 3, 2, 0],
    'eligible': [1, 1, 1, 1, 0, 0, 1, 0]
}

df = pd.DataFrame(data)

X = df.drop('eligible', axis=1)
y = df['eligible']

model = RandomForestClassifier()

model.fit(X, y)

joblib.dump(model, 'scheme_model.pkl')

print("Model trained successfully")