import pandas as pd

def medal_tally(df):
    # Remove duplicates
    df = df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event','Medal'])

    # Group by country
    medal_df = df.groupby('NOC')[['Gold','Silver','Bronze']].sum().reset_index()

    # Sort by Gold
    medal_df = medal_df.sort_values(by='Gold', ascending=False)

    # Total medals
    medal_df['Total'] = medal_df['Gold'] + medal_df['Silver'] + medal_df['Bronze']

    return medal_df