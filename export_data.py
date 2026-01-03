import pandas as pd

def export_data(df):
    df.to_csv("processed_spotify_data.csv", index=False)
    print("Data exported successfully")
