import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor  # Added this missing import
from sklearn.preprocessing import LabelEncoder

def train():
    # 1. Load Data
    df = pd.read_csv('dataset.csv')

    # 2. Preprocessing
    # Encodes 'Yes'/'No' to 1/0
    le = LabelEncoder()
    df['Extracurricular Activities'] = le.fit_transform(df['Extracurricular Activities'])

    # 3. Features and Target
    X = df.drop('Performance Index', axis=1)
    y = df['Performance Index']

    # 4. Split Data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 5. Training
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    # 6. Save the model
    # Note: Ensure the 'performance' folder exists!
    joblib.dump(model, 'performance/model.pkl')

    print("Model trained and saved to performance/model.pkl")