import streamlit as st
import pandas as pd
import altair as alt


THUNDER_BLUE = "#007AC1"
THUNDER_NAVY = "#002D62"
THUNDER_ORANGE = "#EF3B24"
THUNDER_LIGHT = "#F2F7FB"


def grouped_bar_chart(seasons, primary_values, secondary_values, primary_name, secondary_name):
    data = []
    for season, primary, secondary in zip(seasons, primary_values, secondary_values):
        data.append({"Season": season, "Category": primary_name, "Value": primary})
        data.append({"Season": season, "Category": secondary_name, "Value": secondary})

    chart = (
        alt.Chart(pd.DataFrame(data))
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X("Season:N", title="Season", sort=None),
            xOffset="Category:N",
            y=alt.Y("Value:Q", title="Count"),
            color=alt.Color(
                "Category:N",
                scale=alt.Scale(domain=[primary_name, secondary_name], range=[THUNDER_BLUE, THUNDER_ORANGE]),
                legend=alt.Legend(title=None),
            ),
            tooltip=["Season", "Category", "Value"],
        )
    )
    st.altair_chart(chart, width="stretch")


def single_bar_chart(seasons, values, name, color=THUNDER_BLUE):
    chart = (
        alt.Chart(pd.DataFrame({"Season": seasons, name: values}))
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, color=color)
        .encode(
            x=alt.X("Season:N", title="Season", sort=None),
            y=alt.Y(f"{name}:Q", title=name),
            tooltip=["Season", name],
        )
    )
    st.altair_chart(chart, width="stretch")


def signed_differential_chart(seasons, values):
    data = pd.DataFrame({
        "Season": seasons,
        "Scoring Differential": values,
        "Result": ["Positive" if value >= 0 else "Negative" for value in values],
    })

    chart = (
        alt.Chart(data)
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
        .encode(
            x=alt.X("Season:N", title="Season", sort=None),
            y=alt.Y("Scoring Differential:Q", title="Points per game"),
            color=alt.Color(
                "Result:N",
                scale=alt.Scale(
                    domain=["Positive", "Negative"],
                    range=["#2E7D32", "#C62828"],
                ),
                legend=alt.Legend(title="Differential"),
            ),
            tooltip=["Season", "Scoring Differential", "Result"],
        )
    )
    st.altair_chart(chart, width="stretch")


st.set_page_config(
    page_title="OKC Thunder Season Comparison",
    page_icon="⚡",
    layout="wide",
)

st.markdown(
    f"""
    <style>
        .stApp {{ background: linear-gradient(145deg, #f7fbff 0%, #eef5fa 100%); }}
        section[data-testid="stSidebar"] {{ background: {THUNDER_NAVY}; }}
        section[data-testid="stSidebar"] * {{ color: white; }}
        section[data-testid="stSidebar"] hr {{ border-color: rgba(255,255,255,.18); }}
        [data-testid="stMetric"] {{
            background: white;
            border: 1px solid #dce8f1;
            border-radius: 14px;
            padding: 16px;
            box-shadow: 0 4px 18px rgba(0,45,98,.07);
        }}
        [data-testid="stMetricLabel"] {{ color: {THUNDER_NAVY}; font-weight: 700; }}
        [data-testid="stMetricValue"] {{ color: {THUNDER_BLUE}; }}
        .stTabs [aria-selected="true"] {{
            border-bottom-color: {THUNDER_ORANGE} !important;
            color: {THUNDER_NAVY} !important;
        }}
        .thunder-hero {{
            background: linear-gradient(120deg, {THUNDER_NAVY}, {THUNDER_BLUE});
            color: white;
            border-radius: 18px;
            padding: 24px 28px;
            margin: 6px 0 20px 0;
            box-shadow: 0 8px 24px rgba(0,45,98,.16);
        }}
        .thunder-hero h1 {{ color: white; margin: 0; font-size: 2rem; }}
        .thunder-hero p {{ color: #dcecff; margin: 6px 0 0 0; }}
        .source-note {{
            background: #fff4e8;
            border-left: 5px solid {THUNDER_ORANGE};
            border-radius: 8px;
            padding: 10px 14px;
            color: #5a3a24;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Eleven-season starter dataset. 2025-26 regular-season figures are from ESPN;
# earlier split records and scoring values should be verified before publishing.
@st.cache_data
def get_seasons():
    return {
        "2015-16": {
            "wins": 55,
            "losses": 27,
            "home_w": 32,
            "home_l": 9,
            "away_w": 23,
            "away_l": 18,
            "east_w": 21,
            "east_l": 9,
            "west_w": 34,
            "west_l": 18,
            "ppg": 110.2,
            "opp_ppg": 102.9,
        },
        "2016-17": {
            "wins": 47,
            "losses": 35,
            "home_w": 28,
            "home_l": 13,
            "away_w": 19,
            "away_l": 22,
            "east_w": 15,
            "east_l": 15,
            "west_w": 32,
            "west_l": 20,
            "ppg": 106.6,
            "opp_ppg": 105.8,
        },
        "2017-18": {
            "wins": 48,
            "losses": 34,
            "home_w": 27,
            "home_l": 14,
            "away_w": 21,
            "away_l": 20,
            "east_w": 18,
            "east_l": 12,
            "west_w": 30,
            "west_l": 22,
            "ppg": 107.9,
            "opp_ppg": 104.4,
        },
        "2018-19": {
            "wins": 49,
            "losses": 33,
            "home_w": 27,
            "home_l": 14,
            "away_w": 22,
            "away_l": 19,
            "east_w": 18,
            "east_l": 12,
            "west_w": 31,
            "west_l": 21,
            "ppg": 114.5,
            "opp_ppg": 111.1,
        },
        "2019-20": {
            "wins": 44,
            "losses": 28,
            "home_w": 23,
            "home_l": 11,
            "away_w": 21,
            "away_l": 17,
            "east_w": 20,
            "east_l": 6,
            "west_w": 24,
            "west_l": 22,
            "ppg": 113.9,
            "opp_ppg": 111.1,
        },
        "2020-21": {
            "wins": 42,
            "losses": 30,
            "home_w": 20,
            "home_l": 16,
            "away_w": 22,
            "away_l": 14,
            "east_w": 20,
            "east_l": 10,
            "west_w": 22,
            "west_l": 20,
            "ppg": 118.2,
            "opp_ppg": 111.9,
        },
        "2021-22": {
            "wins": 24,
            "losses": 58,
            "home_w": 12,
            "home_l": 29,
            "away_w": 12,
            "away_l": 29,
            "east_w": 8,
            "east_l": 22,
            "west_w": 16,
            "west_l": 36,
            "ppg": 103.7,
            "opp_ppg": 111.0,
        },
        "2022-23": {
            "wins": 40,
            "losses": 42,
            "home_w": 24,
            "home_l": 17,
            "away_w": 16,
            "away_l": 25,
            "east_w": 20,
            "east_l": 10,
            "west_w": 20,
            "west_l": 32,
            "ppg": 117.5,
            "opp_ppg": 116.4,
        },
        "2023-24": {
            "wins": 57,
            "losses": 25,
            "home_w": 33,
            "home_l": 8,
            "away_w": 24,
            "away_l": 17,
            "east_w": 21,
            "east_l": 9,
            "west_w": 36,
            "west_l": 16,
            "ppg": 120.1,
            "opp_ppg": 112.7,
        },
        "2024-25": {
            "wins": 68,
            "losses": 14,
            "home_w": 35,
            "home_l": 6,
            "away_w": 33,
            "away_l": 8,
            "east_w": 26,
            "east_l": 4,
            "west_w": 42,
            "west_l": 10,
            "ppg": 120.5,
            "opp_ppg": 107.6,
        },
        "2025-26": {
            "wins": 64,
            "losses": 18,
            "home_w": 34,
            "home_l": 7,
            "away_w": 30,
            "away_l": 10,
            "east_w": 23,
            "east_l": 7,
            "west_w": 41,
            "west_l": 11,
            "ppg": 119.0,
            "opp_ppg": 107.9,
        },
    }


SEASONS = get_seasons()


def win_percentage(wins, losses):
    games = wins + losses
    return wins / games if games else 0


def scoring_differential(stats):
    return stats["ppg"] - stats["opp_ppg"]


with st.sidebar:
    st.title("⚡ Dashboard Controls")

    selected_seasons = st.multiselect(
        "Seasons",
        list(SEASONS),
        default=list(SEASONS),
    )

    comparison = st.selectbox(
        "Compare",
        ["Overall record", "Home vs. away", "East vs. west"],
    )

    show_notes = st.checkbox("Show record notes", value=True)

    st.divider()
    st.caption("Eleven-season dataset — 2015-16 to 2025-26")


st.markdown(
    f"""
    <div class="thunder-hero">
        <h1>⚡ Oklahoma City Thunder</h1>
        <p>Eleven-season performance, split records, and scoring trends</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="source-note"><b>Data note:</b> 2025-26 regular-season figures are sourced from ESPN. Earlier split records and scoring values should be verified before publishing.</div>',
    unsafe_allow_html=True,
)

if not selected_seasons:
    st.info("Choose at least one season in the sidebar to begin the comparison.")
    st.stop()

# Keep selections chronological, regardless of sidebar selection order.
chronological_seasons = [season for season in SEASONS if season in selected_seasons]
differentials = {
    season: scoring_differential(SEASONS[season])
    for season in chronological_seasons
}

average_differential = sum(differentials.values()) / len(differentials)
best_season = max(differentials, key=lambda season: float(differentials[season]))
worst_season = min(differentials, key=lambda season: float(differentials[season]))

# KPI cards summarize the latest season selected.
season_order = list(SEASONS)
latest_season = max(selected_seasons, key=season_order.index)
latest = SEASONS[latest_season]
latest_games = latest["wins"] + latest["losses"]

previous_season = None
record_delta = None
percentage_delta = None
differential_delta = None
latest_index = chronological_seasons.index(latest_season)

if latest_index > 0:
    previous_season = chronological_seasons[latest_index - 1]
    previous = SEASONS[previous_season]

    record_delta = latest["wins"] - previous["wins"]
    percentage_delta = win_percentage(latest["wins"], latest["losses"]) - win_percentage(previous["wins"], previous["losses"])
    differential_delta = scoring_differential(latest) - scoring_differential(previous)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Latest selected season", latest_season, previous_season)
col2.metric(
    "Record",
    f'{latest["wins"]}-{latest["losses"]}',
    f"{record_delta:+d} wins" if record_delta is not None else None,
)
col3.metric(
    "Win percentage",
    f"{win_percentage(latest['wins'], latest['losses']):.1%}",
    f"{percentage_delta:+.1%}" if percentage_delta is not None else None,
)
col4.metric(
    "Scoring differential",
    f'{scoring_differential(latest):+.1f}',
    f"{differential_delta:+.1f}" if differential_delta is not None else None,
)

st.divider()

comparison_tab, differential_tab, breakdown_tab, data_tab = st.tabs(
    ["📊 Comparison", "📈 Scoring Differential", "🏟️ Record Split", "🗂️ Data"]
)

with comparison_tab:
    if comparison == "Overall record":
        st.subheader("Wins and losses")
        grouped_bar_chart(
            chronological_seasons,
            [SEASONS[season]["wins"] for season in chronological_seasons],
            [SEASONS[season]["losses"] for season in chronological_seasons],
            "Wins",
            "Losses",
        )

    elif comparison == "Home vs. away":
        st.subheader("Wins at home and away")
        grouped_bar_chart(
            chronological_seasons,
            [SEASONS[season]["home_w"] for season in chronological_seasons],
            [SEASONS[season]["away_w"] for season in chronological_seasons],
            "Home wins",
            "Away wins",
        )

    else:
        st.subheader("Wins against the Eastern and Western conferences")
        grouped_bar_chart(
            chronological_seasons,
            [SEASONS[season]["east_w"] for season in chronological_seasons],
            [SEASONS[season]["west_w"] for season in chronological_seasons],
            "East wins",
            "West wins",
        )

    left, right = st.columns(2)

    with left:
        st.subheader("Points per game")
        st.line_chart(
            {
                "Season": chronological_seasons,
                "PPG": [SEASONS[season]["ppg"] for season in chronological_seasons],
            },
            x="Season",
            y="PPG",
        )

    with right:
        st.subheader("Opponent points per game")
        st.line_chart(
            {
                "Season": chronological_seasons,
                "Opponent PPG": [SEASONS[season]["opp_ppg"] for season in chronological_seasons],
            },
            x="Season",
            y="Opponent PPG",
        )

with differential_tab:
    st.subheader("Scoring differential through the years")
    st.caption("Points per game minus opponent points per game; positive means the team outscored opponents by that many points per game.")

    with st.expander("How to read scoring differential"):
        st.write(
            "Scoring differential is calculated by subtracting opponent points per game "
            "from the team's own points per game."
        )
        st.write("- **Positive:** OKC outscored opponents by that many points per game.")
        st.write("- **Negative:** Opponents outscored OKC by that many points per game.")
        st.write("A season with a large positive differential usually indicates strong overall team performance.")

    differential_data = {
        "Season": chronological_seasons,
        "Scoring Differential": [differentials[season] for season in chronological_seasons],
    }
    st.line_chart(differential_data, x="Season", y="Scoring Differential")

    metric1, metric2, metric3 = st.columns(3)
    metric1.metric("Average differential", f"{average_differential:+.1f} points")
    metric2.metric("Best selected season", best_season, f"{differentials[best_season]:+.1f} points")
    metric3.metric("Lowest selected season", worst_season, f"{differentials[worst_season]:+.1f} points")

    st.subheader("Differential by season")
    signed_differential_chart(
        chronological_seasons,
        [differentials[season] for season in chronological_seasons],
    )

    st.metric("Latest selected differential", f"{scoring_differential(latest):+.1f} points")

    st.info(
        "Green bars mean OKC outscored opponents; red bars mean opponents outscored OKC. "
        "Compare the differential with wins and losses to spot strong seasons or close-loss patterns."
    )

with breakdown_tab:
    st.subheader("Location and conference records")

    for start in range(0, len(chronological_seasons), 5):
        seasons_row = chronological_seasons[start:start + 5]
        columns = st.columns(len(seasons_row))

        for column, season in zip(columns, seasons_row):
            stats = SEASONS[season]
            home_games = stats["home_w"] + stats["home_l"]
            away_games = stats["away_w"] + stats["away_l"]
            east_games = stats["east_w"] + stats["east_l"]
            west_games = stats["west_w"] + stats["west_l"]

            with column:
                st.markdown(f"### {season}")
                st.metric("Home", f'{stats["home_w"]}-{stats["home_l"]}')
                st.progress(win_percentage(stats["home_w"], stats["home_l"]))
                st.caption(f"{win_percentage(stats['home_w'], stats['home_l']):.1%} in {home_games} games")

                st.metric("Away", f'{stats["away_w"]}-{stats["away_l"]}')
                st.progress(win_percentage(stats["away_w"], stats["away_l"]))
                st.caption(f"{win_percentage(stats['away_w'], stats['away_l']):.1%} in {away_games} games")

                st.write(f"**East:** {stats['east_w']}-{stats['east_l']}")
                st.write(f"**West:** {stats['west_w']}-{stats['west_l']}")
                st.caption(f"East {win_percentage(stats['east_w'], stats['east_l']):.1%} | West {win_percentage(stats['west_w'], stats['west_l']):.1%}")

        if start + 5 < len(chronological_seasons):
            st.divider()

    if show_notes:
        st.divider()
        st.caption("Tip: home/away and conference splits can reveal strengths that a total record hides.")

with data_tab:
    st.subheader("Selected season data")

    rows = []
    for season in selected_seasons:
        stats = SEASONS[season]
        rows.append(
            {
                "Season": season,
                "Record": f'{stats["wins"]}-{stats["losses"]}',
                "Win %": round(win_percentage(stats["wins"], stats["losses"]), 3),
                "Home": f'{stats["home_w"]}-{stats["home_l"]}',
                "Away": f'{stats["away_w"]}-{stats["away_l"]}',
                "East": f'{stats["east_w"]}-{stats["east_l"]}',
                "West": f'{stats["west_w"]}-{stats["west_l"]}',
                "PPG": stats["ppg"],
                "Opponent PPG": stats["opp_ppg"],
                "Scoring Differential": scoring_differential(stats),
            }
        )

    st.dataframe(rows, width="stretch")