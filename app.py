import streamlit as st
import pandas as pd


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="IPL 2025 Dashboard",
    page_icon="🏏",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🏏 IPL 2025 Data Visualization")
st.write("Interactive analysis of IPL 2025 matches, batting and bowling performance.")


# --------------------------------------------------
# IPL DATA READ KARNA
# --------------------------------------------------

matches = pd.read_csv("matches.csv")


# --------------------------------------------------
# DASHBOARD KPI CARDS
# --------------------------------------------------

st.subheader("IPL 2025 Overview")

total_matches = len(matches)
total_teams = matches["team1"].nunique()
total_tosses = len(matches)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Matches", total_matches)

with col2:
    st.metric("Teams", total_teams)

with col3:
    st.metric("Total Tosses", total_tosses)


# --------------------------------------------------
# TEAM SELECTOR
# --------------------------------------------------

st.subheader("Select Team")

teams = ["All"] + sorted(
    matches["team1"].dropna().unique().tolist()
)

selected_team = st.selectbox(
    "Choose a team:",
    teams
)

if selected_team == "All":
    filtered_matches = matches
else:
    filtered_matches = matches[
        (matches["team1"] == selected_team) |
        (matches["team2"] == selected_team)
    ]

st.write(f"### Matches for {selected_team}")

st.dataframe(
    filtered_matches,
    use_container_width=True
)


# --------------------------------------------------
# TEAM-WISE WINS CHART
# --------------------------------------------------

st.subheader("🏆 Team-wise Wins")

wins = matches["match_winner"].value_counts()

st.bar_chart(wins)


# --------------------------------------------------
# TOSS DECISION ANALYSIS
# --------------------------------------------------

st.subheader("🪙 Toss Decision")

toss_decision = matches["toss_decision"].value_counts()

st.bar_chart(toss_decision)


# Toss Decision Percentage

toss_percentage = (
    matches["toss_decision"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

st.write("### Toss Decision Percentage")

st.dataframe(
    toss_percentage,
    use_container_width=True
)


# --------------------------------------------------
# ORANGE CAP
# --------------------------------------------------

st.subheader("🟠 Orange Cap")

orange_cap = pd.read_csv("orange_cap.csv")

st.dataframe(
    orange_cap,
    use_container_width=True
)


# Top 5 Run Scorers

st.subheader("Top 5 Run Scorers")

top_5 = orange_cap.head(5)

st.dataframe(
    top_5,
    use_container_width=True
)


# Orange Cap Leader

st.subheader("Orange Cap Leader")

player_col = next(
    col for col in orange_cap.columns
    if col.lower() in ["batter", "player", "batsman", "name"]
)

runs_col = next(
    col for col in orange_cap.columns
    if col.lower() == "runs"
)

top_scorer = orange_cap.iloc[0]

st.metric(
    "Orange Cap Leader",
    top_scorer[player_col],
    f"{top_scorer[runs_col]} Runs"
)


# --------------------------------------------------
# PURPLE CAP
# --------------------------------------------------

st.subheader("🟣 Purple Cap")

purple_cap = pd.read_csv("purple_cap.csv")

st.dataframe(
    purple_cap,
    use_container_width=True
)


# Top 5 Wicket Takers

st.subheader("Top 5 Wicket Takers")

top_5_bowlers = purple_cap.head(5)

st.dataframe(
    top_5_bowlers,
    use_container_width=True
)


# Purple Cap Leader

st.subheader("Purple Cap Leader")

st.metric(
    "Purple Cap Leader",
    purple_cap.iloc[0]["Bowler"],
    f"{purple_cap.iloc[0]['Wickets']} Wickets"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.write(
    "IPL 2025 Data Visualization Dashboard | "
    "Built with Python, Pandas and Streamlit"
)