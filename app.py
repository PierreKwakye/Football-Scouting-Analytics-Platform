import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from statsbombpy import sb

st.set_page_config(page_title="Football Analytics Platform", page_icon="⚽", layout="wide")
st.title("⚽ Football Analytics & Scouting Platform")
st.write("Explore football competitions, teams, players, and match statistics using StatsBomb Open Data. Purely done for practice purposes")

#Retrieves the competition, match, and match events data
@st.cache_data(show_spinner=False)
def load_competitions():
    return sb.competitions()

@st.cache_data(show_spinner=False)
def load_matches(competition_id, season_id):
    return sb.matches(competition_id=competition_id, season_id=season_id)

@st.cache_data (show_spinner=False)
def load_match_events(match_ids):
    events = []

    for match_id in match_ids:
        try:
            events.append(sb.events(match_id=match_id))
        except Exception:
            pass

    return pd.concat(events, ignore_index=True) if events else pd.DataFrame()

#Ensures the shots_statsbomb_xg is numeric to avoid any possible errors when using math operations
def prepare_events(events):
    events = events.copy()
    events["shot_statsbomb_xg"] = pd.to_numeric(events["shot_statsbomb_xg"], errors="coerce")
    return events
