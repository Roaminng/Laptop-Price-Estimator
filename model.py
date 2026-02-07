import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor

# 1. Load the data
df = pd.read_csv('data.csv')

# 2. Cleaning
# Convert Ram to numeric (e.g., '8GB' -> 8)
df['Ram'] = df['Ram'].astype(str).str.extract('(\d+)').astype(float)

# 3. Feature Selection
# Choosing the columns that exist in your Excel photo
features = ['brand', 'processor', 'CPU', 'Ram', 'Ram_type', 'ROM', 'ROM_type', 'GPU', 'OS']
X = df[features]
y = np.log(df['price']) # Log transform for better accuracy

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.15, random_state=42)

# 4. Pipeline Setup
# ColumnTransformer handles the text categories (OneHotEncoding)
step1 = ColumnTransformer(transformers=[
    ('encoder', OneHotEncoder(sparse_output=False, drop='first', handle_unknown='ignore'), [0, 1, 2, 4, 5, 6, 7, 8])
], remainder='passthrough')

step2 = RandomForestRegressor(n_estimators=100, random_state=42)

pipe = Pipeline([
    ('step1', step1),
    ('step2', step2)
])

pipe.fit(X_train, y_train)

# 5. Save the new files
pickle.dump(pipe, open('pipe.pkl', 'wb'))
pickle.dump(df, open('df.pkl', 'wb'))

print(" model files created successfully!")