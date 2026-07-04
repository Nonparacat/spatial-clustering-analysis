from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data_sample" / "sample_spatial_data.csv"
FIGURE_DIR = BASE_DIR / "figures"
FIGURE_DIR.mkdir(exist_ok=True)

FEATURES = [
    "productivity_index",
    "climate_index",
    "soil_index",
    "vegetation_index",
]


def load_data(path: Path) -> pd.DataFrame:
    """Load sample spatial data."""
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")
    return pd.read_csv(path)


def run_clustering(df: pd.DataFrame, n_clusters: int = 4) -> pd.DataFrame:
    """Run preprocessing and K-Means clustering."""
    model = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("kmeans", KMeans(n_clusters=n_clusters, random_state=42, n_init=10)),
        ]
    )

    cluster_labels = model.fit_predict(df[FEATURES])
    result = df.copy()
    result["cluster"] = cluster_labels
    return result


def save_cluster_scatter(df: pd.DataFrame) -> None:
    """Save a scatter plot of spatial clusters."""
    plt.figure(figsize=(8, 6))
    scatter = plt.scatter(
        df["longitude"],
        df["latitude"],
        c=df["cluster"],
        alpha=0.75,
    )
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Spatial Clustering Result")
    plt.colorbar(scatter, label="Cluster")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "cluster_scatter.png", dpi=160)
    plt.close()


def save_feature_means(df: pd.DataFrame) -> pd.DataFrame:
    """Save a bar chart of mean feature values by cluster."""
    feature_means = df.groupby("cluster")[FEATURES].mean().round(3)
    feature_means.plot(kind="bar", figsize=(9, 6))
    plt.xlabel("Cluster")
    plt.ylabel("Mean Value")
    plt.title("Mean Feature Values by Cluster")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "cluster_feature_means.png", dpi=160)
    plt.close()
    return feature_means


def main() -> None:
    df = load_data(DATA_PATH)
    print("Data shape:", df.shape)
    print("\\nMissing values:")
    print(df.isna().sum())

    result = run_clustering(df, n_clusters=4)
    save_cluster_scatter(result)
    feature_means = save_feature_means(result)

    output_path = BASE_DIR / "data_sample" / "sample_spatial_data_with_clusters.csv"
    result.to_csv(output_path, index=False)

    print("\\nCluster counts:")
    print(result["cluster"].value_counts().sort_index())

    print("\\nFeature means by cluster:")
    print(feature_means)

    print(f"\\nClustered data saved to: {output_path}")
    print(f"Figures saved to: {FIGURE_DIR}")


if __name__ == "__main__":
    main()
