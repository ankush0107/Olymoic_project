import pandas as pd
import streamlit as st

from Data.models.src.data_prep import preprocess
from Data.models.src.hepler import medal_tally

df = preprocess()

user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally','Overall Analysis','Country-wise Analysis','Athlete-wise Analysis')
)

st.dataframe(df)
if user_menu=='Medal Tally':
   medal_tally_df = medal_tally(df)
  


   st.dataframe(medal_tally_df)