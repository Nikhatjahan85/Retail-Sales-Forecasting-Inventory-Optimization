
from sklearn.ensemble import RandomForestRegressor

def train_model(df):
    X = df[["lag_1", "rolling_mean"]]
    y = df["Sales"]

    model = RandomForestRegressor()
    model.fit(X, y)
    return model

def predict(model, df):
    X = df[["lag_1", "rolling_mean"]]
    return model.predict(X)