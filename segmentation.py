from sklearn.cluster import KMeans

def perform_clustering(data):

    kmeans = KMeans(
        n_clusters=5,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(data)

    return labels