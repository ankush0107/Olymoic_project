import pandas as pd


df = pd.read_csv('Data/athlete_events.csv')
df_region = pd.read_csv('Data/noc_regions.csv')

def preprocess(df,df_region):
    # global df,df_region
    # filtering for summer olympics
    df = df[df['Season']=='Summer']

    # merge with df_region

    df = df.merge(df_region,on='NOC',how='left')

    # dropping Duplicates
    df.drop_duplicates(inplace=True)

    # one hot encoding 
    df = pd.concat([df, pd.get_dummies(df['Medal'])],axis=1)

    return df