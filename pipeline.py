from parse_logs import parse_log_file
from database import init_db, insert_logs, query_errors

def run_pipeline():
    # Step 1: Initialize DB
    init_db()

    # Step 2: Parse logs
    df = parse_log_file("logs/sample.log")

    # Step 3: Insert into DB
    insert_logs(df)

    # Step 4: Quick check
    rows = query_errors(limit=5)
    print("Inserted logs:")
    for row in rows:
        print(row)

if __name__ == "__main__":
    run_pipeline()