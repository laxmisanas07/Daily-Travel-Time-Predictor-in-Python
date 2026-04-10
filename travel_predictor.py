import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load data
data = pd.read_csv("travel_data.csv")

# Clean column names
data.columns = data.columns.str.strip()

# Features & target
X = data[['Distance', 'Time_of_Day', 'Traffic_Level']]
y = data['Travel_Time']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# ✅ Proper input with column names
input_data = pd.DataFrame({
    'Distance': [8],
    'Time_of_Day': [2],
    'Traffic_Level': [3]
})

# Prediction
pred = model.predict(input_data)

# Clean output
print(f"Estimated Travel Time: {pred[0]:.2f} minutes")