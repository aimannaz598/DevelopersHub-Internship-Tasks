import kagglehub
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import os

# Download dataset
path = kagglehub.dataset_download("vjchoudhary7/customer-segmentation-tutorial-in-python")

print("Dataset Path:", path)

# Find CSV file
csv_file = os.path.join(path, "Mall_Customers.csv")

# Load dataset
df = pd.read_csv(csv_file)

print(df.head())

# Features for clustering
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

# KMeans
kmeans = KMeans(n_clusters=5, random_state=42)
df['Cluster'] = kmeans.fit_predict(X)

# Save result on Desktop
desktop_file = r"C:\Users\ALHARAM\Desktop\Task2_Customer_Segments.csv"
df.to_csv(desktop_file, index=False)

# Graph
plt.figure(figsize=(8,6))
plt.scatter(
    X['Annual Income (k$)'],
    X['Spending Score (1-100)'],
    c=df['Cluster']
)

plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.title("Customer Segmentation")
plt.show()

print("Task2 completed!")
print("Result saved on Desktop")