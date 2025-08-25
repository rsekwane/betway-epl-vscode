def build_features(results_df, odds_df):
    df = results_df.merge(odds_df, how="inner", on=["Date", "HomeTeam", "AwayTeam"])

    for col in ["betway_home_odds", "betway_draw_odds", "betway_away_odds"]:
        df[col.replace("odds", "prob")] = 1 / df[col]

    df["y"] = df["FTR"].map({"H": 0, "D": 1, "A": 2})
    return df.dropna()
