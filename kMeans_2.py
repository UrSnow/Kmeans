import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Load the dataset
df = pd.read_excel('OnlineRetail.xlsx')
print(df.head())

# Select the features for clustering
df = df[['UnitPrice', 'Quantity']].dropna()
dataset = df.values

#normalize the dataset
dataset = (dataset - dataset.mean(axis= 0))/ dataset.std(axis =0)

np.random.seed(42)  # For reproducibility

k =2

centroids = dataset[np.random.choice(len(dataset), k, replace=False)]
max_iters = 100

for i in range(max_iters):
    #step 1: calculate distances

    distances = np.linalg.norm(dataset[:, np.newaxis] - centroids, axis =2)

    #step 2: assign clusters
    labels = np.argmin(distances, axis =1)

    #step 3: update centroids
    new_centroids = np.array([dataset[labels == cluster_id].mean(axis= 0)
                              if len(dataset[labels == cluster_id]) >0
                              else
                              centroids[cluster_id]
                              for cluster_id in range(k)])
    #step 4: check for convergence
    if np.allclose(centroids, new_centroids):
        print(f"Centroids have converged at iteration: {i}")
        break
    centroids = new_centroids
print("Final centroids:")
print(centroids)
print("Cluster labels:")
print(labels)

plt.scatter(dataset[:,0], dataset[:, 1], c=labels, cmap='viridis')  
plt.scatter(centroids[:, 0], centroids[:, 1], c='red', marker='X', s=150)
plt.title('K-Means Clustering') 
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.legend(['Data Points', 'Centroids'])
plt.show()
