def create_features(df):
    df = df.sort_values("Date")
    df["lag_1"] = df["Sales"].shift(1)
    df["rolling_mean"] = df["Sales"].rolling(7).mean()
    df = df.dropna()
    return df