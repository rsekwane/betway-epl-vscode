from src import data_loader, feature_engineering, model, predictor

def main():
    print("🔹 Loading historical EPL data...")
    df_results = data_loader.load_results()

    print("🔹 Fetching Betway odds (historical)...")
    df_odds = data_loader.fetch_odds(season="2024-2025")

    print("🔹 Merging & engineering features...")
    df = feature_engineering.build_features(df_results, df_odds)

    print("🔹 Training model...")
    clf, X_test, y_test = model.train_and_save(df)

    print("🔹 Fetching upcoming fixtures for 2025-2026...")
    df_fixtures, df_odds_upcoming = data_loader.fetch_fixtures()

    print("🔹 Predicting future match outcomes...")
    predictions = predictor.predict_upcoming(clf, df_fixtures, df_odds_upcoming)

    print("✅ Saving predictions to outputs/predictions.csv")
    predictions.to_csv("outputs/predictions.csv", index=False)


if __name__ == "__main__":
    main()
