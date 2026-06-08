from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

def apply_pca(data):

    pca = PCA(n_components=2)

    reduced_data = pca.fit_transform(data)

    return reduced_data


def plot_clusters(reduced_data, labels):

    plt.figure(figsize=(10,6))

    plt.scatter(
        reduced_data[:,0],
        reduced_data[:,1],
        c=labels,
        cmap="viridis",
        s=100
    )

    plt.title("Customer Segmentation using PCA")
    plt.xlabel("PCA Component 1")
    plt.ylabel("PCA Component 2")

    plt.savefig("reports/pca_plot.png")

    plt.show()