import sqlite3

def save_to_csv(df, path):
    df.to_csv(path, index=False)

def load_to_db(df):
    conn = sqlite3.connect("users.db")
    df.to_sql("users", conn, if_exists="replace", index=False)
    conn.close()
