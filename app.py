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

#Gets shots, passing, and defensive stats
def get_shot_stats(data):
    shots = data[data["type"] == "Shot"]
    total = len(shots)
    goals = (shots["shot_outcome"] == "Goal").sum()
    on_target = shots["shot_outcome"].isin(["Goal", "Saved", "Saved to Post"]).sum()

    return {
        "Shots": total,
        "Goals": goals,
        "xG": round(shots["shot_statsbomb_xg"].sum(), 2),
        "Shots on Target": on_target,
        "Conversion Rate": round(goals / total * 100, 2) if total else 0
    }

def get_passing_stats(data):
    passes = data[data["type"] == "Pass"]
    total = len(passes)
    completed = passes["pass_outcome"].isna().sum()
    key_passes = passes["pass_shot_assist"].fillna(False).astype(bool).sum()

    return {
        "Passes": total,
        "Completed Passes": completed,
        "Pass Completion %": round(completed / total * 100, 2) if total else 0,
        "Key Passes": key_passes
    }

def get_defensive_stats(data):
    types = ["Interception", "Pressure", "Clearance", "Duel", "Block"]
    defensive = data[data["type"].isin(types)]

    return {
        "Defensive Actions": len(defensive),
        "Interceptions": (data["type"] == "Interception").sum(),
        "Pressures": (data["type"] == "Pressure").sum(),
        "Clearances": (data["type"] == "Clearance").sum(),
        "Duels": (data["type"] == "Duel").sum()
    }

def get_player_stats(data):
    return {
        **get_shot_stats(data),
        **get_passing_stats(data),
        **get_defensive_stats(data),
        "Assists": data["pass_goal_assist"].fillna(False).astype(bool).sum()
    }
