from sklearn.preprocessing import StandardScaler

def transform_data(df):
    scaler = StandardScaler()
    num_cols = ['age','listening_time','songs_played_per_day',
                'skip_rate','ads_listened_per_week']
    df[num_cols] = scaler.fit_transform(df[num_cols])
    return df
