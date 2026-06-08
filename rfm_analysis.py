def calculate_rfm(df):

    df["Recency"] = 100 - df["Spending Score"]

    df["Frequency"] = df["Spending Score"]

    df["Monetary"] = df["Annual Income (₹)"]

    return df