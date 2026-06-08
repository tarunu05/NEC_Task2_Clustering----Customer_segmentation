import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data():
    df = pd.read_csv("data/mall_customers_india.csv")
    return df

def preprocess_data(df):

    features = df[
        [
            "Age",
            "Annual Income (₹)",
            "Spending Score"
        ]
    ]

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(features)

    return scaled_data