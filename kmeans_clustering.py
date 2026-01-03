from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def kmeans_model(df):
    X = df[['listening_time','songs_played_per_day']]
    kmeans = KMeans(n_clusters=3, random_state=42)
    df['cluster'] = kmeans.fit_predict(X)

    plt.scatter(X['listening_time'], X['songs_played_per_day'], c=df['cluster'])
    plt.xlabel("Listening Time")
    plt.ylabel("Songs Played")
    plt.title("K-Means Clustering")
    plt.show()
