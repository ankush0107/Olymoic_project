import pandas as pd

def preprocess():
    df = pd.read_csv('data/athlete_events.csv')
    df_region = pd.read_csv('data/noc_regions.csv')

    # Merge datasets
    df = df.merge(df_region, on="NOC", how='left')

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # One-hot encoding medals
    df = pd.concat([df, pd.get_dummies(df['Medal']).astype(int)], axis=1)

    return df