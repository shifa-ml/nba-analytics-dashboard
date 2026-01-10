import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# Page config
# --------------------------------------------------
st.set_page_config(
    page_title="NBA Analytics Dashboard",
    layout="wide"
)

# --------------------------------------------------
# Load data
# --------------------------------------------------
@st.cache_data
def load_data():
    player_df = pd.read_csv("data/processed/player_master.csv")
    team_df = pd.read_csv("data/processed/team_master.csv")
    return player_df, team_df

player_df, team_df = load_data()

# --------------------------------------------------
# Sidebar filters
# --------------------------------------------------
st.sidebar.header("Filters")

season = st.sidebar.selectbox(
    "Select Season",
    sorted(team_df["SEASON"].unique())
)

conference = st.sidebar.radio(
    "Conference",
    ["All", "East", "West"]
)

team = st.sidebar.selectbox(
    "Select Team",
    ["All"] + sorted(team_df["TEAM_NAME_x"].unique())
)

player = st.sidebar.selectbox(
    "Select Player",
    ["All"] + sorted(player_df["PLAYER_NAME"].unique())
)

# --------------------------------------------------
# Filtering logic
# --------------------------------------------------
filtered_team = team_df[team_df["SEASON"] == season]
filtered_player = player_df[player_df["SEASON"] == season]

if conference != "All":
    filtered_team = filtered_team[filtered_team["CONFERENCE"] == conference]

if team != "All":
    filtered_team = filtered_team[filtered_team["TEAM_NAME_x"] == team]
    team_ids = filtered_team["TEAM_ID"].unique()
    filtered_player = filtered_player[filtered_player["TEAM_ID"].isin(team_ids)]

if player != "All":
    filtered_player = filtered_player[filtered_player["PLAYER_NAME"] == player]

# --------------------------------------------------
# Header
# --------------------------------------------------
st.title("🏀 NBA Analytics Dashboard (2003–Present)")
st.caption("Interactive insights into teams, players, and league trends")

# --------------------------------------------------
# KPI Metrics
# --------------------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg Team PTS", round(filtered_team["team_pts"].mean(), 1))
col2.metric("Avg Efficiency", round(filtered_player["avg_efficiency"].mean(), 2))
col3.metric("Teams", filtered_team["TEAM_NAME_x"].nunique())
col4.metric("Players", filtered_player["PLAYER_NAME"].nunique())

# --------------------------------------------------
# Team Efficiency
# --------------------------------------------------
st.subheader("Team Efficiency Comparison")

if filtered_team.empty:
    st.warning("No team data available.")
else:
    fig = px.bar(
        filtered_team,
        x="TEAM_NAME_x",
        y="team_efficiency",
        title="Team Efficiency Comparison"
    )
    st.plotly_chart(fig, use_container_width=True, key="team_efficiency")

# --------------------------------------------------
# Season-wise scoring trend
# --------------------------------------------------
st.subheader("Season-wise Scoring Trend")

season_trend = (
    team_df.groupby("SEASON")["team_pts"]
    .mean()
    .reset_index()
)

fig = px.line(
    season_trend,
    x="SEASON",
    y="team_pts",
    markers=True,
    title="Average Team Points per Season"
)

st.plotly_chart(fig, use_container_width=True, key="season_trend")

# --------------------------------------------------
# Home vs Away Performance
# --------------------------------------------------
st.subheader("Home vs Away Performance")

if filtered_team.empty:
    st.warning("No home/away data available.")
else:
    home_away = filtered_team.melt(
        id_vars="TEAM_NAME_x",
        value_vars=["HOME_WIN_PCT", "AWAY_WIN_PCT"],
        var_name="Location",
        value_name="Win Percentage"
    )

    fig = px.bar(
        home_away,
        x="TEAM_NAME_x",
        y="Win Percentage",
        color="Location",
        barmode="group",
        title="Home vs Away Win Percentage"
    )
    st.plotly_chart(fig, use_container_width=True, key="home_vs_away")

# --------------------------------------------------
# Player Performance
# --------------------------------------------------
st.subheader("Top Players: Scoring vs Efficiency")

if filtered_player.empty:
    st.warning("No player data available.")
else:
    max_players = st.slider(
        "Number of players to display",
        min_value=5,
        max_value=100,
        value=25,
        step=5
    )

    scope = st.radio(
        "Player scope",
        ["Current filters", "All teams (selected season)"],
        horizontal=True
    )

    if scope == "All teams (selected season)":
        base_df = player_df[player_df["SEASON"] == season]
    else:
        base_df = filtered_player

    st.caption(
        f"Showing up to {max_players} players "
        f"({len(base_df)} available in current scope)."
    )

    plot_df = base_df.dropna(
        subset=["avg_pts", "avg_efficiency", "games_played"]
    )

    top_players = (
        plot_df
        .sort_values("avg_pts", ascending=False)
        .head(max_players)
    )

    fig = px.scatter(
        top_players,
        x="avg_pts",
        y="avg_efficiency",
        size="games_played",
        color="TEAM_ID",
        hover_name="PLAYER_NAME",
        title=f"Top {max_players} Players: Scoring vs Efficiency"
    )

    st.plotly_chart(fig, use_container_width=True, key="player_efficiency")
# --------------------------------------------------
# Team Consistency
# --------------------------------------------------
st.subheader("Team Consistency Analysis")

if filtered_player.empty or filtered_team.empty:
    st.warning("No consistency data available.")
else:
    team_consistency = (
        filtered_player.groupby("TEAM_ID")["consistency_score"]
        .mean()
        .reset_index()
        .merge(
            filtered_team[["TEAM_ID", "TEAM_NAME_x"]],
            on="TEAM_ID",
            how="left"
        )
    )

    fig = px.bar(
        team_consistency.sort_values("consistency_score", ascending=False),
        x="TEAM_NAME_x",
        y="consistency_score",
        title="Most Consistent Teams"
    )
    st.plotly_chart(fig, use_container_width=True, key="team_consistency")

# --------------------------------------------------
# East vs West
# --------------------------------------------------
st.subheader("Eastern vs Western Conference Comparison")

conf_stats = (
    filtered_team.groupby("CONFERENCE")
    .agg(
        Avg_Points=("team_pts", "mean"),
        Avg_WinPct=("WIN_PCT", "mean")
    )
    .reset_index()
)

fig = px.bar(
    conf_stats,
    x="CONFERENCE",
    y=["Avg_Points", "Avg_WinPct"],
    barmode="group",
    title="Eastern vs Western Conference Performance"
)

st.plotly_chart(fig, use_container_width=True, key="conf_compare")



