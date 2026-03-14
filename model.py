import pandas as pd
from sklearn.cluster import KMeans

def detect_theft(data):

    X = data[['Month1','Month2','Month3','Month4']]

    model = KMeans(n_clusters=2)

    clusters = model.fit_predict(X)

    data['Cluster'] = clusters

    # Convert cluster to status
    data['Status'] = data['Cluster'].replace(
        {0:"Normal",1:"Suspicious"}
    )

    return data
