def profile_clusters(df):

    profile = df.groupby("Cluster").agg({

        "Age":"mean",

        "Annual Income (₹)":"mean",

        "Spending Score":"mean"

    })

    return profile