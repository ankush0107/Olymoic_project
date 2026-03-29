import streamlit as st
import  pandas as pd
from src.data_prep import preprocess
from src.helper import medal_tally,country_year_list

df = pd.read_csv('Data/athlete_events.csv')
df_region = pd.read_csv('Data/noc_regions.csv')

df =  preprocess(df,df_region)

user_menu =  st.sidebar.radio(
    'Select an Option',
    ('Medal Tally','Overall Analysis','Country wise Analysis','Athlete wise Analysis')

)

st.dataframe(df)

if user_menu=='Medal Tally':
    st.header("Medal Tally")
    years,country = country_year_list(df)
    selected_year = st.sidebar.selectbox("Select year",years)

    selected_country = st.sidebar.selectbox("Select country",country)
    medal = medal_tally(df)
    st.dataframe(medal)