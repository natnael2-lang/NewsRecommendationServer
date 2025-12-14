import psycopg2

try:
    conn = psycopg2.connect(
        "postgresql://postgres:<password>@db.ufpzhgmlkhmljqlrulcp.supabase.co:5432/postgres"
    )
    print("Connected successfully!")
    conn.close()
except Exception as e:
    print("Connection failed:", e)