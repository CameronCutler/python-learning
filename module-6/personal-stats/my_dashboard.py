import streamlit as st


st.set_page_config(
    page_title="OKC Thunder Season Comparison",
    page_icon="⚡",
    layout="wide",
)

# Eleven-season starter dataset. 2025-26 regular-season figures are from ESPN;
# earlier split records and scoring values should be verified before publishing.
SEASONS = {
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


st.title("Oklahoma City Thunder")
st.subheader("Eleven-season comparison")
st.caption("2025-26 regular-season data sourced from ESPN; verify earlier split records and scoring values before publishing")

if not selected_seasons:
    st.info("Choose at least one season from the sidebar.")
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

col1, col2, col3, col4 = st.columns(4)
col1.metric("Latest selected season", latest_season)
col2.metric("Record", f'{latest["wins"]}-{latest["losses"]}')
col3.metric("Win percentage", f"{win_percentage(latest['wins'], latest['losses']):.1%}")
col4.metric("Scoring differential", f'{scoring_differential(latest):+.1f}')

st.divider()

comparison_tab, differential_tab, breakdown_tab, data_tab = st.tabs(
    ["📊 Comparison", "📈 Scoring Differential", "🏟️ Record Split", "🗂️ Data"]
)

with comparison_tab:
    if comparison == "Overall record":
        st.subheader("Wins and losses")
        chart_data = {
            "Season": selected_seasons,
            "Wins": [SEASONS[season]["wins"] for season in selected_seasons],
            "Losses": [SEASONS[season]["losses"] for season in selected_seasons],
        }
        st.bar_chart(chart_data, x="Season", y=["Wins", "Losses"])

    elif comparison == "Home vs. away":
        st.subheader("Wins at home and away")
        chart_data = {
            "Season": selected_seasons,
            "Home wins": [SEASONS[season]["home_w"] for season in selected_seasons],
            "Away wins": [SEASONS[season]["away_w"] for season in selected_seasons],
        }
        st.bar_chart(chart_data, x="Season", y=["Home wins", "Away wins"])

    else:
        st.subheader("Wins against the Eastern and Western conferences")
        chart_data = {
            "Season": selected_seasons,
            "East wins": [SEASONS[season]["east_w"] for season in selected_seasons],
            "West wins": [SEASONS[season]["west_w"] for season in selected_seasons],
        }
        st.bar_chart(chart_data, x="Season", y=["East wins", "West wins"])

    left, right = st.columns(2)

    with left:
        st.subheader("Points per game")
        st.line_chart(
            {
                "Season": selected_seasons,
                "PPG": [SEASONS[season]["ppg"] for season in selected_seasons],
            },
            x="Season",
            y="PPG",
        )

    with right:
        st.subheader("Opponent points per game")
        st.line_chart(
            {
                "Season": selected_seasons,
                "Opponent PPG": [SEASONS[season]["opp_ppg"] for season in selected_seasons],
            },
            x="Season",
            y="Opponent PPG",
        )

    st.subheader("Scoring differential")
    chart_data = {
        "Season": selected_seasons,
        "Differential": [scoring_differential(SEASONS[season]) for season in selected_seasons],
    }
    st.bar_chart(chart_data, x="Season", y="Differential")

    st.metric("Latest scoring differential", f"{scoring_differential(latest):+.1f}")

    st.subheader("Scoring differential trends")
    st.write(
        "Tip: consider how the scoring differential aligns with wins and losses. A higher differential with fewer wins may indicate close losses; a lower differential with more wins might show strong defense or lucky outcomes."
    )

    diff_trend_data = {
        "Season": chronological_seasons,
        "Differential": [differentials[season] for season in chronological_seasons],
    }
    st.line_chart(diff_trend_data, x="Season", y="Differential")

    st.metric("Average differential", f"{average_differential:+.1f}")
    st.metric("Best season differential", f"{differentials[best_season]:+.1f}", best_season)
    st.metric("Worst season differential", f"{differentials[worst_season]:+.1f}", worst_season)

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
    st.bar_chart(differential_data, x="Season", y="Scoring Differential")

    ranked_seasons = sorted(differentials, key=lambda season: float(differentials[season]), reverse=True)
    ranking_rows = [
        {
            "Rank": rank,
            "Season": season,
            "Scoring Differential": f"{differentials[season]:+.1f}",
            "Win Percentage": f"{win_percentage(SEASONS[season]['wins'], SEASONS[season]['losses']):.1%}",
        }
        for rank, season in enumerate(ranked_seasons, start=1)
    ]
    st.dataframe(ranking_rows, use_container_width=True, hide_index=True)

with breakdown_tab:
    st.subheader("Location and conference records")

    for start in range(0, len(selected_seasons), 5):
        seasons_row = selected_seasons[start:start + 5]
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

        if start + 5 < len(selected_seasons):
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

    st.dataframe(rows, use_container_width=True)