from src.data_preprocessing import load_data
from src.feature_engineering import create_features
from src.model import train_model, predict
from src.inventory import inventory_policy
from src.visualization import plot_sales

# Load data
df = load_data("data/retail_data.csv")

# Feature engineering
df = create_features(df)

# Train model
model = train_model(df)

# Prediction
pred = predict(model, df)

# Inventory calculation
result = inventory_policy(pred, on_hand=100)

print(result)

# Visualization
plot_sales(df)