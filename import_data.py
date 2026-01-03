import pandas as pd

def load_data():
    df = pd.read_csv("spotify_churn_dataset.csv")
    print("First 5 rows:\n", df.head())
    print("\nDataset Info:")
    print(df.info())
    return df
