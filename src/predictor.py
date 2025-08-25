def predict_upcoming(clf, fixtures_df, odds_df):
    df = odds_df.copy()

    df["betway_home_prob"] = 1 / df["betway_home_odds"]
    df["betway_draw_prob"] = 1 / df["betway_draw_odds"]
    df["betway_away_prob"] = 1 / df["betway_away_odds"]

    X_pred = df[["betway_home_prob", "betway_draw_prob", "betway_away_prob"]]
    df["prediction"] = clf.predict(X_pred)

    mapping = {0: "Home Win", 1: "Draw", 2: "Away Win"}
    df["prediction_label"] = df["prediction"].map(mapping)
    return df[["Date", "HomeTeam", "AwayTeam", "prediction_label"]]
