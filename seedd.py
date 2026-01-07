import pandas as pd
import random
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta

# ==========================================
# CONFIG
# ==========================================
DB_PASSWORD = '12345'   # 🔴 use your real password
DB_NAME = 'churn_db'
DB_USER = 'postgres'
DB_HOST = '127.0.0.1'
DB_PORT = '5432'

engine = create_engine(
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ==========================================
# DATA GENERATION
# ==========================================
def generate_data():
    print(f"🔌 Connecting to database '{DB_NAME}'...")
    print("🌱 Generating synthetic churn data...")

    n_customers = 1000
    rows = []

    for i in range(1, n_customers + 1):
        join_date = datetime.now() - timedelta(days=random.randint(30, 730))
        gender = random.choice(['Male', 'Female'])
        region = random.choice(['North', 'South', 'East', 'West'])
        is_churn = random.random() < 0.2

        if is_churn:
            status = 'Cancelled'
            tickets = random.randint(3, 10)
            logins = random.randint(0, 5)
            spend = random.uniform(50, 200)
        else:
            status = 'Active'
            tickets = random.randint(0, 2)
            logins = random.randint(10, 30)
            spend = random.uniform(500, 2000)

        rows.append((
            i, f"Cust_{i}", gender, region, join_date,
            status, round(spend, 2), tickets, logins
        ))

    df = pd.DataFrame(rows, columns=[
        'customer_id', 'name', 'gender', 'region',
        'join_date', 'status',
        'total_spend', 'support_tickets', 'login_count'
    ])

    with engine.begin() as conn:
        print("💾 Resetting tables...")

        conn.execute(text("DROP TABLE IF EXISTS transactions CASCADE;"))
        conn.execute(text("DROP TABLE IF EXISTS customers CASCADE;"))

        print("📥 Creating customers table...")
        conn.execute(text("""
            CREATE TABLE customers (
                customer_id INT PRIMARY KEY,
                name TEXT,
                gender TEXT,
                region TEXT,
                join_date TIMESTAMP,
                status TEXT,
                total_spend FLOAT,
                support_tickets INT,
                login_count INT
            );
        """))

        print("📥 Inserting customer data...")
        df.to_sql('customers', conn, if_exists='append', index=False)

        print("📥 Creating transactions table...")
        conn.execute(text("""
            CREATE TABLE transactions (
                transaction_id SERIAL PRIMARY KEY,
                customer_id INT REFERENCES customers(customer_id),
                amount FLOAT,
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """))

    print("✅ SUCCESS! Database populated with 1000 customers.")

# ==========================================
# RUN
# ==========================================
if __name__ == "__main__":
    try:
        generate_data()
    except Exception as e:
        print("\n ERROR:", e)
