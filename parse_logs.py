import re
import pandas as pd

LOG_PATTERN = re.compile(r"\[(.*?)\]\s+(\w+)\s+(ERROR|WARN)\s+(\w+)\s+(.*)")

def parse_log_file(file_path):
    records = []
    with open(file_path, "r") as f:
        for line in f:
            match = LOG_PATTERN.match(line)
            if match:
                timestamp, service, severity, code, message = match.groups()
                records.append({
                    "Timestamp": timestamp,
                    "Service": service,
                    "Severity": severity,
                    "Error_Code": code,
                    "Message": message
                })
    return pd.DataFrame(records)

if __name__ == "__main__":
    df = parse_log_file("logs/sample.log")
    print(df.head())