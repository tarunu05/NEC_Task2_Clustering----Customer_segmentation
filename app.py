import pandas as pd

from src.data_preprocessing import (
    load_data,
    preprocess_data
)

from src.segmentation import (
    perform_clustering
)

from src.pca_visualization import (
    apply_pca,
    plot_clusters
)

from src.rfm_analysis import (
    calculate_rfm
)

from src.cluster_profiling import (
    profile_clusters
)

print("Loading Dataset...")

df = load_data()

print(df.head())

print("\nPerforming RFM Analysis...")

df = calculate_rfm(df)

print("\nPreprocessing Data...")

scaled_data = preprocess_data(df)

print("\nPerforming Clustering...")

labels = perform_clustering(scaled_data)

df["Cluster"] = labels

print("\nApplying PCA...")

reduced_data = apply_pca(scaled_data)

print("\nGenerating Plot...")

plot_clusters(
    reduced_data,
    labels
)

print("\nCluster Summary")

profile = profile_clusters(df)

print(profile)

profile.to_csv(
    "reports/cluster_report.csv"
)

print(
    "\nProject Executed Successfully!"
)