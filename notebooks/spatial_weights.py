import numpy as np, pandas as pd, geopandas as gpd
from scipy import sparse
from libpysal.weights import KNN, WSP

def load_segments():
    roads = gpd.read_parquet("data/clean/roads_clean.parquet")
    c = roads.geometry.centroid
    return roads, np.column_stack([c.x, c.y])

def knn_weights(coords, k=5):
    w = KNN.from_array(coords, k=k)
    w.transform = "r"          # each row averages its k neighbors
    return w

def network_weights():
    A = sparse.load_npz("data/clean/adjacency.npz")
    w = WSP(A).to_W(silence_warnings=True)
    w.transform = "r"
    return w

def network_seg_ids():
    """seg_id of each row of adjacency.npz, in order.

    adjacency.npz covers only the segments of roads_clean.parquet that have 2020 traffic
    (a_2020_p >= 0: 292,155 of 292,940), in roads_clean row order. Use this to line up any
    values (residuals, log traffic) with network_weights(): values.set_index("seg_id").loc[network_seg_ids()].
    """
    roads = pd.read_parquet("data/clean/roads_clean.parquet", columns=["seg_id", "a_2020_p"])
    n = sparse.load_npz("data/clean/adjacency.npz").shape[0]
    if n == len(roads):
        return roads["seg_id"].to_numpy()
    ids = roads.loc[roads["a_2020_p"] >= 0, "seg_id"].to_numpy()
    assert len(ids) == n, f"adjacency.npz has {n:,} rows; expected {len(roads):,} or {len(ids):,}"
    return ids
