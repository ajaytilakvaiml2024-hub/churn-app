import pandas as pd
from sqlalchemy import create_engine, text
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# ==========================================
# 1. CONNECT TO DB
# ==========================================
# 🔴 UPDATE PASSWORD HERE TOO
DB_PASSWORD = 'POSTGRESQL341' 
connection_str = f"postgresql+psycopg2://postgres:{DB_PASSWORD}@localhost:5432/churn_db"
engine = create_engine(connection_str)

print("🔄 Loading data from Database...")

# ==========================================
# 2. LOAD & CLEAN DATA
# ==========================================
query = "SELECT * FROM customers"
df = pd.read_sql(text(query), engine)

# Convert Categorical Data to Numbers (0/1)
# 1 if Gender is Male, 0 if Female
# 1 if Region is North, 0 if not, etc.
X = pd.get_dummies(df[['gender', 'region', 'total_spend', 'support_tickets', 'login_count']], drop_first=True)

# Target: 1 if Cancelled, 0 if Active
y = df['status'].apply(lambda x: 1 if x == 'Cancelled' else 0)

# ==========================================
# 3. TRAIN MODEL
# ==========================================
print("🤖 Training Random Forest Model...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"🎯 Model Accuracy: {acc:.2%}")

# ==========================================
# 4. SAVE BRAIN 🧠
# ==========================================
# We save the model AND the column names so the App knows what to expect
joblib.dump(model, 'churn_model.pkl')
joblib.dump(X.columns, 'model_columns.pkl')

print("💾 Model saved as 'churn_model.pkl'")
print("👉 You are ready for the Final Phase (The Web App)!")
