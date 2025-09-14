import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import statsmodels.api as sm

# Generate synthetic data
np.random.seed(42)
n_samples = 100

data = {
    'PlayerID': range(1, n_samples + 1),
    'RegularSeasonPoints': np.random.randint(10, 30, n_samples),
    'RegularSeasonAssists': np.random.randint(2, 10, n_samples),
    'RegularSeasonRebounds': np.random.randint(3, 12, n_samples),
    'RegularSeasonUsageRate': np.random.uniform(0.15, 0.35, n_samples),
    'ClutchPointsAttempted': np.random.randint(1, 6, n_samples),
    'ClutchPointsMade': np.random.randint(0, 4, n_samples),
    'PressureIndex': np.random.uniform(0.5, 1.5, n_samples), # Represents in-game pressure
    'PlayoffClutchPoints': np.random.randint(2, 8, n_samples) # Target variable
}

df = pd.DataFrame(data)

# Feature Engineering (example: clutch shooting percentage)
df['ClutchShootingPercentage'] = df['ClutchPointsMade'] / df['ClutchPointsAttempted']
df['ClutchShootingPercentage'] = df['ClutchShootingPercentage'].replace([np.inf, -np.inf], 0) # Handle division by zero

# Define features (X) and target (y)
features = ['RegularSeasonPoints', 'RegularSeasonAssists', 'RegularSeasonRebounds',
            'RegularSeasonUsageRate', 'ClutchPointsAttempted', 'PressureIndex', 'ClutchShootingPercentage']
target = 'PlayoffClutchPoints'

X = df[features]
y = df[target]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a linear regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error: {mse}")
print(f"R-squared: {r2}")

# Statistical Analysis using statsmodels
X_train_sm = sm.add_constant(X_train) # Add a constant for the intercept
model_sm = sm.OLS(y_train, X_train_sm).fit()

print(model_sm.summary())

# Identify potentially undervalued players (example: high residual)
residuals = y_test - y_pred
undervalued_threshold = residuals.quantile(0.75) # Top 25% of residuals
undervalued_players = df.loc[X_test.index[residuals > undervalued_threshold], 'PlayerID'].tolist()

print(f"Potentially Undervalued Players (Player IDs): {undervalued_players}")