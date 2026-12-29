import streamlit as st
import plotly.express as px
import statsbombpy as sb
from statsbombpy import sb
import pandas as pd

competitions = sb.competitions()

st.title("Soccer Analytics Platform")

#Competition selectbox
st.sidebar.subheader("Competitions")
competiton_names = competitions["competition_name"].unique()
selected_competition = st.sidebar.selectbox("Select Competition", options=competiton_names)

#Season selectbox
available_seasons = competitions[competitions["competition_name"] == selected_competition]["season_name"].unique()
st.sidebar.subheader("Seasons")
selected_season = st.sidebar.selectbox("Select Season", options=available_seasons)

#Selected Country
selected_country = competitions.loc[competitions["competition_name"] == selected_competition,"country_name"].iloc[0]

#Selected Gender
selected_gender = competitions.loc[competitions["competition_name"] == selected_competition,"competition_gender"].iloc[0]

Overview,League_Statistics,Player_Statistics,Team_Statistics,Individual_Statistics= st.tabs(["Overview","League Statistics","Player Statistics","Team Statistics","Individual Statistics"])

#Overview Page
with Overview:
    col1,col2= st.columns(2)
    col1.metric("Competition" ,selected_competition)
    col2.metric("Season" ,selected_season)

    col3,col4 = st.columns(2)
    col3.metric("Country/Continent", selected_country)
    col4.metric("Gender", selected_gender)
