import pandas as pd, sqlite3, sys

def etl(csv_path: str, table: str = "items"):
    df = pd.read_csv(csv_path)
    assert not df.empty, "Empty CSV"
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
    con = sqlite3.connect("warehouse.db")
    df.to_sql(table, con, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into {table}!")

if __name__ == '__main__':
    etl(sys.argv[1] if len(sys.argv) > 1 else 'sample.csv')
