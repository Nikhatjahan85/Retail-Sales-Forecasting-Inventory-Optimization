import pandas as pd

def load_data(path):
    df = pd.read_csv(path, parse_dates=["Date"])
    df = df.dropna()
    return df